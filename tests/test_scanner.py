import hashlib
import io
import json
import unittest
from pathlib import Path
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import scanner


class ClassifierTests(unittest.TestCase):
    def test_affiliate_automation_detected(self):
        result = scanner.classify_text("Affiliate program with referral links, commission tracking and automated payouts")
        self.assertIn("affiliate_referral", result["categories"])
        self.assertGreaterEqual(result["revenue_relevance_score"], 18)
        self.assertEqual(result["revenue_relevance"], "DIRECT_MONETIZATION")

    def test_trading_not_claimed_as_verified_profit(self):
        result = scanner.classify_text("Algorithmic crypto trading bot with backtesting and arbitrage strategies")
        self.assertIn("trading_quant", result["categories"])
        self.assertEqual(result["revenue_relevance"], "SPECULATIVE_FINANCIAL_ACTIVITY")

    def test_payment_and_subscription_detected(self):
        result = scanner.classify_text("SaaS subscription billing, checkout, invoices and recurring payments")
        self.assertIn("saas_billing", result["categories"])
        self.assertIn("saas_billing", result["categories"])

    def test_generic_automation_not_overstated(self):
        result = scanner.classify_text("A simple file watcher and desktop automation utility")
        self.assertEqual(result["revenue_relevance"], "REVIEW_REQUIRED")
        self.assertEqual(result["classification_confidence"], "INSUFFICIENT_SIGNAL")

    def test_sponsor_badges_do_not_count_as_funding_evidence(self):
        readme = """# OAuth2 client
A Ruby wrapper for the OAuth 2.0 and OpenID Connect authorization frameworks.

[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-pink)](https://github.com/sponsors/example)
<a href="https://github.com/sponsors/example"><img src="https://img.shields.io/badge/sponsor-support-pink" alt="Sponsor"></a>
"""
        overview = scanner.extract_readme_signal_text(readme)
        result = scanner.classify_text(readme, signal_text="example/oauth2 " + overview)
        self.assertNotIn("Sponsor", overview)
        self.assertNotIn("open_source_funding", result["revenue_signal_categories"])
        self.assertEqual(result["revenue_relevance"], "REVIEW_REQUIRED")

    def test_substantive_funding_section_remains_a_valid_signal(self):
        readme = "# Maintainer funding\n\nWe accept recurring support through GitHub Sponsors and open-source grants."
        overview = scanner.extract_readme_signal_text(readme)
        result = scanner.classify_text(readme, signal_text="example/project " + overview)
        self.assertIn("open_source_funding", result["revenue_signal_categories"])
        self.assertEqual(result["revenue_relevance"], "DIRECT_MONETIZATION")

    def test_full_readme_tables_do_not_inflate_revenue_score(self):
        full_readme = """# AWS SDK for Ruby

The official AWS SDK for Ruby helps developers integrate with AWS services.

| Service | Module |
| --- | --- |
| AWS Marketplace | Aws::MarketplaceCatalog |
| Payment services | Aws::Payment |
| Subscription services | Aws::Subscriptions |
"""
        overview = scanner.extract_readme_signal_text(full_readme)
        result = scanner.classify_text(full_readme, signal_text="aws/aws-sdk-ruby Official AWS SDK for Ruby " + overview)
        self.assertNotIn("AWS Marketplace", overview)
        self.assertEqual(result["revenue_relevance"], "REVIEW_REQUIRED")
        self.assertLess(result["revenue_relevance_score"], scanner.CONFIG["minimum_revenue_relevance_score"])
        # Full-document category tags are not generated from rows dropped by the overview extractor.
        self.assertIn("saas_billing", result["categories"])
        self.assertNotIn("payment_infrastructure", result["categories"])

    def test_official_plugin_catalog_is_reference_directory(self):
        text = "Official Cursor plugins for popular developer tools. Each plugin is a standalone directory at the repository root with its own plugin manifest."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "cursor/plugins")
        self.assertEqual(result["repository_type"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertFalse(scanner.is_rankable_candidate(result))

    def test_new_grad_and_remote_job_collections_are_opportunity_directories(self):
        new_grad = "2026 & 2027 New grad full-time roles in SWE, Quant, and PM. Use this repo to share and keep track of entry-level software jobs."
        remote_jobs = "README collection of remote job opportunities from around the world."
        a = scanner.apply_repository_type(scanner.classify_text(new_grad), new_grad, "vanshb03/New-Grad-2027")
        b = scanner.apply_repository_type(scanner.classify_text(remote_jobs), remote_jobs, "maurobonfietti/remote-jobs")
        self.assertEqual(a["repository_type"], "OPPORTUNITY_DIRECTORY")
        self.assertEqual(b["repository_type"], "OPPORTUNITY_DIRECTORY")

    def test_review_required_records_never_enter_candidate_ranking(self):
        row = {
            "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
            "repository_lifecycle_state": "ACTIVE",
            "revenue_relevance": "REVIEW_REQUIRED",
            "revenue_relevance_score": 95,
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "a" * 64,
            "classification_version": scanner.CLASSIFICATION_VERSION,
        }
        self.assertFalse(scanner.is_rankable_candidate(row))
        row["revenue_relevance"] = "DIRECT_MONETIZATION"
        self.assertTrue(scanner.is_rankable_candidate(row))

    def test_resource_directory_is_not_ranked_as_a_revenue_product(self):
        text = "A list of free self-hosted services and web applications with ecommerce, payment, billing, subscriptions and affiliate integrations."
        base = scanner.classify_text(text)
        result = scanner.apply_repository_type(base, text, "awesome-selfhosted/awesome-selfhosted")
        self.assertEqual(result["repository_type"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertLess(result["revenue_relevance_score"], scanner.CONFIG["minimum_revenue_relevance_score"])
        self.assertEqual(result["business_model_candidates"], [])

    def test_public_api_reference_list_is_excluded_from_product_shortlist(self):
        text = "A collaborative list of public APIs for developers, including payment gateways and trading APIs."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "marcelscruz/public-apis")
        self.assertEqual(result["repository_type"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")

    def test_internship_and_interview_directory_is_not_a_revenue_product(self):
        text = "A daily updated list of tech company internships, interview questions and online assessments."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "vanshb03/Summer2027-Internships")
        self.assertEqual(result["repository_type"], "OPPORTUNITY_DIRECTORY")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")

    def test_known_internship_directory_false_positive_is_excluded(self):
        text = "Collection of Summer, Fall, Spring 2027 tech internships!"
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "vanshb03/Summer2027-Internships")
        self.assertEqual(result["repository_type"], "OPPORTUNITY_DIRECTORY")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")

    def test_interview_oa_directory_false_positive_is_excluded(self):
        text = "Daily updated list of Tech Company OAs and Interview Problems. Save your time from finding them all over the internet."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "perixtar/Tech-OA-Interview-Questions")
        self.assertEqual(result["repository_type"], "OPPORTUNITY_DIRECTORY")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")

    def test_generic_profit_and_volume_terms_are_not_revenue_claim_evidence(self):
        result = scanner.classify_text("A guide to improve profit margins and analyse trading volume.")
        self.assertFalse(result["revenue_claims_detected"])

    def test_security_poc_collection_is_not_direct_monetization(self):
        text = "Reproduce DeFi hacked incidents using Foundry. A security research collection of exploit proof-of-concepts."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "SunWeb3Sec/DeFiHackLabs")
        self.assertEqual(result["repository_type"], "SECURITY_RESEARCH_COLLECTION")
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")

    def test_genuine_ecommerce_software_is_not_excluded(self):
        text = "Open source multi-vendor ecommerce platform with payment checkout, seller commissions and payouts."
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "bagisto/bagisto")
        self.assertEqual(result["repository_type"], "SOFTWARE_OR_INFRASTRUCTURE_PROJECT")
        self.assertEqual(result["revenue_relevance"], "DIRECT_MONETIZATION")

    def test_claim_words_are_not_independent_proof(self):
        result = scanner.classify_text("This bot generated revenue and profit for customers through affiliate sales")
        self.assertTrue(result["revenue_claims_detected"])

    def test_sponsorship_and_bounty_categories_detected(self):
        result = scanner.classify_text("GitHub Sponsors funding and bug bounty security rewards for open source maintainers")
        self.assertIn("open_source_funding", result["categories"])
        self.assertIn("bounty_rewards", result["categories"])
        self.assertEqual(result["revenue_relevance"], "DIRECT_MONETIZATION")

    def test_erp_accounting_and_invoicing_path_detected(self):
        result = scanner.classify_text("ERP software with accounting, invoicing, CRM and order management")
        self.assertIn("business_automation", result["categories"])
        self.assertIn("payment_infrastructure", result["categories"])
        self.assertEqual(result["revenue_relevance"], "DIRECT_MONETIZATION")

    def test_customer_support_is_revenue_enabling_not_direct_income(self):
        result = scanner.classify_text("Customer support platform with live chat, helpdesk and an AI agent")
        self.assertIn("business_automation", result["categories"])
        self.assertEqual(result["revenue_relevance"], "REVENUE_ENABLING_INFRASTRUCTURE")

    def test_analytics_and_revenue_attribution_detected(self):
        result = scanner.classify_text("Privacy-first web analytics with conversion tracking and revenue attribution")
        self.assertIn("marketing_automation", result["categories"])
        self.assertEqual(result["revenue_relevance"], "CUSTOMER_ACQUISITION_AND_CONVERSION")

    def test_customer_feedback_surveys_are_demand_research(self):
        result = scanner.classify_text("Customer feedback survey platform for customer research and conversion optimisation")
        self.assertIn("marketing_automation", result["categories"])
        self.assertIn("customer feedback", result["category_match_terms"]["marketing_automation"])
        self.assertIn("survey platform", result["category_match_terms"]["marketing_automation"])

    def test_short_acronym_does_not_match_inside_another_word(self):
        result = scanner.classify_text("Define key goals and track conversions with privacy-first web analytics")
        self.assertNotIn("defi_finance", result["categories"])
        self.assertIn("marketing_automation", result["categories"])


    def test_api_evangelist_third_party_api_profiles_are_not_products(self):
        text = """# Octane
<!-- API-EVANGELIST-PROVENANCE:BEGIN -->
**This is not our API.** This repository is an independent, third-party profile of a company's
publicly available API surface. We profile this API; we do not operate it.
<!-- API-EVANGELIST-PROVENANCE:END -->
Usage-based pricing and monetization platform with a REST API for managing meters,
pricing plans, customer entitlements, and real-time usage tracking for SaaS products.
"""
        result = scanner.apply_repository_type(scanner.classify_text(text), text, "api-evangelist/octane")
        self.assertEqual(result["repository_type"], "THIRD_PARTY_API_PROFILE")
        self.assertIn("third-party API profile", result["repository_type_reason"])
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertEqual(result["business_model_candidates"], [])
        self.assertFalse(scanner.is_metadata_candidate_eligible(result))

    def test_related_api_evangelist_profiles_are_excluded(self):
        provenance = """API-EVANGELIST-PROVENANCE:BEGIN
This is not our API. This repository is an independent, third-party profile of a company's
publicly available API surface. We profile this API; we do not operate it.
API-EVANGELIST-PROVENANCE:END"""
        for full_name in ("api-evangelist/spod", "api-evangelist/polar-sh"):
            result = scanner.apply_repository_type(scanner.classify_text(provenance), provenance, full_name)
            self.assertEqual(result["repository_type"], "THIRD_PARTY_API_PROFILE")
            self.assertFalse(scanner.is_metadata_candidate_eligible(result))

    def test_genuine_api_product_and_sdk_are_not_filtered_as_profiles(self):
        api_product = """A first-party hosted API product operated by this company.
        Developers create API keys, consume metered endpoints, and subscribe to usage-based plans."""
        product = scanner.apply_repository_type(
            scanner.classify_text(api_product), api_product, "acme/hosted-api"
        )
        self.assertEqual(product["repository_type"], "SOFTWARE_OR_INFRASTRUCTURE_PROJECT")
        self.assertEqual(product["revenue_relevance"], "DIRECT_MONETIZATION")

        sdk_text = """Official Python SDK for Acme's API. This software authenticates and calls
        our own hosted API product; it is maintained by the API operator."""
        sdk = scanner.apply_repository_type(
            scanner.classify_text(sdk_text), sdk_text, "acme/python-sdk"
        )
        self.assertEqual(sdk["repository_type"], "SOFTWARE_OR_INFRASTRUCTURE_PROJECT")


    def test_n8n_workflow_template_portfolio_is_not_deployable_software(self):
        text = """# n8n Workflow Portfolio
A collection of 115 production-style n8n automations covering AI agents, RAG systems,
e-commerce operations, real estate and HR document processing. Each workflow lives in its
own folder as a ready-to-import JSON file with a README explaining setup.
In n8n, go to Workflows -> Import from File and select the JSON.
The workflows are templates and require the user's connected credentials.
"""
        result = scanner.apply_repository_type(
            scanner.classify_text(text), text, "Redsf/n8n-workflows"
        )
        self.assertEqual(result["repository_type"], "WORKFLOW_TEMPLATE_COLLECTION")
        self.assertIn("workflow templates", result["repository_type_reason"])
        self.assertEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertEqual(result["business_model_candidates"], [])
        self.assertFalse(scanner.is_metadata_candidate_eligible(result))
        self.assertFalse(scanner.is_rankable_candidate(result))

    def test_actual_n8n_workflow_engine_remains_software(self):
        text = """n8n is a source-available workflow automation platform.
        Create, execute, monitor and manage workflows, credentials, triggers,
        webhooks and integrations in a self-hosted automation runtime."""
        result = scanner.apply_repository_type(
            scanner.classify_text(text), text, "n8n-io/n8n"
        )
        self.assertEqual(result["repository_type"], "SOFTWARE_OR_INFRASTRUCTURE_PROJECT")
        self.assertNotEqual(result["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")


class PersistenceTests(unittest.TestCase):
    def test_merge_cannot_reinflate_filtered_reference_score(self):
        old = {
            "repository_id": "ref-1", "full_name": "example/awesome-tools",
            "pushed_at": "2026-12-16T00:00:00Z",
            "repository_type": "REFERENCE_OR_RESOURCE_DIRECTORY",
            "repository_type_reason": "Curated resource directory",
            "revenue_relevance": "REFERENCE_OR_RESOURCE_DIRECTORY",
            "revenue_relevance_score": 100,
            "classification_confidence": "TYPE_FILTERED_REFERENCE_COLLECTION",
            "business_model_candidates": [],
            "evidence_status": "REFERENCE_CONTENT_ONLY",
            "categories": ["payment_infrastructure"],
        }
        new = {
            "repository_id": "ref-1", "full_name": "example/awesome-tools",
            "pushed_at": "2026-12-16T00:00:00Z",
            "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
            "revenue_relevance": "DIRECT_MONETIZATION",
            "revenue_relevance_score": 100,
            "classification_confidence": "HIGH_RULE_SIGNAL",
            "business_model_candidates": ["subscription"],
            "categories": ["saas_billing"],
        }
        merged = scanner.merge_record(old, new)
        self.assertEqual(merged["repository_type"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertEqual(merged["revenue_relevance"], "REFERENCE_OR_RESOURCE_DIRECTORY")
        self.assertLess(merged["revenue_relevance_score"], scanner.CONFIG["minimum_revenue_relevance_score"])
        self.assertEqual(merged["business_model_candidates"], [])
        self.assertFalse(scanner.is_rankable_candidate(merged))

    def test_repository_name_reuse_supersedes_older_identity(self):
        records = {
            "old-id": {
                "repository_id": "old-id", "full_name": "example/reused-name",
                "created_at": "2026-12-01T00:00:00Z",
                "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
                "revenue_relevance": "DIRECT_MONETIZATION",
                "revenue_relevance_score": 50,
            },
            "new-id": {
                "repository_id": "new-id", "full_name": "example/reused-name",
                "created_at": "2026-12-17T00:00:00Z",
                "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
                "revenue_relevance": "DIRECT_MONETIZATION",
                "revenue_relevance_score": 50,
                "readme_status": "FETCHED_AND_ANALYZED",
                "readme_sha256": "b" * 64,
                "classification_version": scanner.CLASSIFICATION_VERSION,
            },
        }
        scanner.reconcile_repository_name_reuse(records)
        self.assertEqual(records["old-id"]["repository_lifecycle_state"], "SUPERSEDED_NAME_REUSE")
        self.assertEqual(records["old-id"]["superseded_by_repository_id"], "new-id")
        self.assertEqual(records["new-id"]["repository_lifecycle_state"], "ACTIVE")
        self.assertFalse(scanner.is_rankable_candidate(records["old-id"]))
        self.assertTrue(scanner.is_rankable_candidate(records["new-id"]))

    def test_rankable_candidate_fails_closed_for_unclassified_types(self):
        verified = {
            "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
            "repository_lifecycle_state": "ACTIVE",
            "revenue_relevance": "DIRECT_MONETIZATION",
            "revenue_relevance_score": 42,
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "a" * 64,
            "classification_version": scanner.CLASSIFICATION_VERSION,
        }
        for record in (
            {"revenue_relevance_score": 100, "revenue_relevance": "DIRECT_MONETIZATION"},
            {"repository_type": None, "revenue_relevance": "DIRECT_MONETIZATION", "revenue_relevance_score": 100},
            {"repository_type": "UNKNOWN", "revenue_relevance": "DIRECT_MONETIZATION", "revenue_relevance_score": 100},
        ):
            self.assertFalse(scanner.is_rankable_candidate(record))
        self.assertTrue(scanner.is_rankable_candidate(verified))

    def test_metadata_only_lead_cannot_enter_verified_shortlist(self):
        row = {
            "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
            "repository_lifecycle_state": "ACTIVE",
            "revenue_relevance": "DIRECT_MONETIZATION",
            "revenue_relevance_score": 90,
            "readme_status": "NOT_ATTEMPTED",
        }
        self.assertTrue(scanner.is_metadata_candidate_eligible(row))
        self.assertFalse(scanner.is_rankable_candidate(row))
        row.update({
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "a" * 64,
            "classification_version": "2.0-overview-scoped",
        })
        self.assertFalse(scanner.is_rankable_candidate(row))
        row["classification_version"] = scanner.CLASSIFICATION_VERSION
        self.assertTrue(scanner.is_rankable_candidate(row))

    def test_rankable_candidate_excludes_reference_types_even_when_score_is_high(self):
        for repo_type in ("REFERENCE_OR_RESOURCE_DIRECTORY", "OPPORTUNITY_DIRECTORY", "SECURITY_RESEARCH_COLLECTION"):
            self.assertFalse(scanner.is_rankable_candidate({
                "repository_type": repo_type,
                "revenue_relevance": "DIRECT_MONETIZATION",
                "revenue_relevance_score": 100,
            }))
        self.assertTrue(scanner.is_rankable_candidate({
            "repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT",
            "repository_lifecycle_state": "ACTIVE",
            "revenue_relevance": "DIRECT_MONETIZATION",
            "revenue_relevance_score": 42,
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "b" * 64,
            "classification_version": scanner.CLASSIFICATION_VERSION,
        }))

    def test_verified_readme_with_unknown_repository_type_is_requeued(self):
        row = {
            "repository_type": None,
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "a" * 64,
            "pushed_at": "2026-12-16T00:00:00Z",
            "analyzed_pushed_at": "2026-12-16T00:00:00Z",
        }
        self.assertTrue(scanner.needs_readme_analysis(row))
        self.assertFalse(scanner.needs_readme_hash_analysis(row))
        row["repository_type"] = "SOFTWARE_OR_INFRASTRUCTURE_PROJECT"
        row["classification_version"] = scanner.CLASSIFICATION_VERSION
        self.assertFalse(scanner.needs_readme_analysis(row))

    def test_unknown_repository_types_are_prioritized_in_readme_backlog(self):
        unknown = {"repository_type": None, "first_discovered_at": "2025-01-01T00:00:00Z", "stars": 1}
        classified = {"repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT", "revenue_relevance": "DIRECT_MONETIZATION", "revenue_relevance_score": 90, "first_discovered_at": "2020-01-01T00:00:00Z", "stars": 999999}
        self.assertLess(scanner.readme_backlog_sort_key(unknown), scanner.readme_backlog_sort_key(classified))

    def test_candidate_readmes_are_prioritized_over_review_required_records(self):
        candidate = {"repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT", "revenue_relevance": "DIRECT_MONETIZATION", "revenue_relevance_score": 50, "first_discovered_at": "2026-01-01", "stars": 10}
        review = {"repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT", "revenue_relevance": "REVIEW_REQUIRED", "revenue_relevance_score": 95, "first_discovered_at": "2020-01-01", "stars": 999999}
        self.assertLess(scanner.readme_backlog_sort_key(candidate), scanner.readme_backlog_sort_key(review))

    def test_old_hashed_readmes_are_queued_for_classification_version_refresh(self):
        stale = {"repository_type": "SOFTWARE_OR_INFRASTRUCTURE_PROJECT", "readme_status": "FETCHED_AND_ANALYZED", "readme_sha256": "a" * 64, "classification_version": "1.0"}
        current = dict(stale, classification_version=scanner.CLASSIFICATION_VERSION)
        self.assertTrue(scanner.needs_readme_classification_refresh(stale))
        self.assertTrue(scanner.needs_readme_analysis(stale))
        self.assertFalse(scanner.needs_readme_classification_refresh(current))

    def test_merge_preserves_first_discovered_and_never_verifies_revenue(self):
        old = {
            "repository_id": "1", "full_name": "a/b", "first_discovered_at": "2026-01-01T00:00:00Z",
            "actual_revenue_verified": False, "search_discovery_queries": ["affiliate"],
            "pushed_at": "2026-01-02T00:00:00Z", "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": "abc", "evidence_status": "CAPABILITY_DOCUMENTED",
            "categories": ["affiliate_referral"], "revenue_relevance_score": 50
        }
        new = {
            "repository_id": "1", "full_name": "a/b", "first_discovered_at": "2026-02-01T00:00:00Z",
            "actual_revenue_verified": True, "search_discovery_queries": ["subscription"],
            "pushed_at": "2026-01-02T00:00:00Z", "readme_status": "NOT_ATTEMPTED",
            "readme_sha256": None, "evidence_status": "CAPABILITY_DOCUMENTED_METADATA_ONLY",
            "categories": ["saas_billing"], "revenue_relevance_score": 30
        }
        merged = scanner.merge_record(old, new)
        self.assertEqual(merged["first_discovered_at"], old["first_discovered_at"])
        self.assertFalse(merged["actual_revenue_verified"])
        self.assertEqual(merged["readme_status"], "FETCHED_AND_ANALYZED")
        self.assertEqual(merged["readme_sha256"], "abc")
        self.assertIn("saas_billing", merged["categories"])

    def test_pushed_revision_change_resets_readme_analysis(self):
        old = {"full_name": "a/b", "pushed_at": "2026-01-01T00:00:00Z", "readme_status": "FETCHED_AND_ANALYZED", "readme_sha256": "abc", "actual_revenue_verified": False}
        new = {"full_name": "a/b", "pushed_at": "2026-02-01T00:00:00Z", "readme_status": "NOT_ATTEMPTED", "actual_revenue_verified": False}
        merged = scanner.merge_record(old, new)
        self.assertEqual(merged["readme_status"], "NOT_ATTEMPTED")
        self.assertIsNone(merged["readme_sha256"])

    def test_seed_is_separated_from_catalog(self):
        seed = json.loads((ROOT / "seed/initial_candidates.json").read_text(encoding="utf-8"))
        self.assertIn("not_verified", seed["seed_type"])
        self.assertEqual(len(seed["repositories"]), 41)
        self.assertEqual(len({row["full_name"].lower() for row in seed["repositories"]}), 41)
        self.assertTrue(all(row.get("actual_revenue_verified") is False for row in seed["repositories"]))

    def test_repository_record_tolerates_null_license_and_malformed_topics(self):
        item = {
            "id": 123,
            "full_name": "example/shop",
            "name": "shop",
            "description": "Open-source ecommerce marketplace with checkout and payment processing",
            "topics": [" ecommerce ", None, 7, "", "payments"],
            "license": {"name": None, "spdx_id": None},
        }
        record = scanner.repository_record(item, "ecommerce marketplace", "updated")
        self.assertEqual(record["topics"], ["ecommerce", "payments"])
        self.assertIn("ecommerce_marketplace", record["categories"])
        self.assertIn("payment_infrastructure", record["categories"])

    def test_research_catalog_contains_unique_unverified_records_with_verified_hashes(self):
        path = ROOT / "data/catalog/repositories.jsonl"
        records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        identities = [str(row.get("repository_id") or row["full_name"].lower()) for row in records]
        self.assertGreaterEqual(len(records), 41)
        # Repository ID is immutable; owner/name can legitimately be reused after deletion.
        self.assertEqual(len(identities), len(set(identities)))
        self.assertTrue(all(row.get("actual_revenue_verified") is False for row in records))
        self.assertTrue(all(row.get("net_profit_verified", False) is False for row in records))
        verified = [row for row in records if scanner.has_valid_readme_sha256(row)]
        report = json.loads((ROOT / "data/reports/latest_summary.json").read_text(encoding="utf-8"))
        unavailable = [row for row in records if row.get("readme_status") == "NOT_FOUND_OR_UNAVAILABLE"]
        self.assertEqual(len(unavailable), report["readme_unavailable_records"])
        pending = [row for row in records if scanner.needs_readme_hash_analysis(row)]
        type_review = [row for row in records if row.get("readme_status") == "FETCHED_AND_ANALYZED" and scanner.has_valid_readme_sha256(row) and scanner.is_unclassified_repository_type(row)]
        classification_refresh = [row for row in records if scanner.needs_readme_classification_refresh(row)]
        analysis_queue = [row for row in records if scanner.needs_readme_analysis(row)]
        self.assertEqual(len(verified), report["readme_hash_verified_records"])
        self.assertEqual(len(pending), report["readme_backlog_records"])
        self.assertEqual(len(verified) + len(unavailable) + len(pending), len(records))
        # The committed report may have been generated by an older classifier version.
        # Only compare its queue count when its provenance matches this scanner build.
        # After a classifier version bump, every previously hashed README is re-queued.
        report_version = report.get("classification_version")
        if report_version == scanner.CLASSIFICATION_VERSION:
            self.assertEqual(len(classification_refresh), report["classification_refresh_backlog_records"])
        else:
            self.assertEqual(
                len(classification_refresh),
                sum(
                    1 for row in verified
                    if not scanner.is_unclassified_repository_type(row)
                    and row.get("classification_version") != scanner.CLASSIFICATION_VERSION
                )
            )
        self.assertEqual(len(analysis_queue), len(pending) + len(type_review) + len(classification_refresh))
        self.assertTrue(all(row.get("readme_status") == "FETCHED_AND_ANALYZED" for row in verified))
        self.assertTrue(all(row.get("actual_revenue_verified") is False for row in records))
        self.assertTrue(all(row.get("net_profit_verified", False) is False for row in records))

    def test_read_catalog_backfills_unverified_financial_flags(self):
        with patch.object(scanner, "JSONL_PATH", ROOT / "data/state/test-catalog-backfill.jsonl"):
            test_path = scanner.JSONL_PATH
            test_path.parent.mkdir(parents=True, exist_ok=True)
            test_path.write_text(json.dumps({"repository_id": "test-1", "full_name": "example/test"}) + "\n", encoding="utf-8")
            try:
                loaded = scanner.read_catalog()
            finally:
                test_path.unlink(missing_ok=True)
        row = loaded["test-1"]
        self.assertIs(row["actual_revenue_verified"], False)
        self.assertIs(row["net_profit_verified"], False)

    def test_imported_readme_without_sha256_is_refetched(self):
        row = {
            "readme_status": "FETCHED_AND_ANALYZED",
            "readme_sha256": None,
            "pushed_at": "2026-12-16T00:00:00Z",
            "analyzed_pushed_at": "2026-12-16T00:00:00Z",
        }
        self.assertTrue(scanner.needs_readme_hash_analysis(row))
        row["readme_sha256"] = "a" * 64
        self.assertFalse(scanner.needs_readme_hash_analysis(row))

    def test_readme_sha256_must_be_a_full_hex_digest(self):
        for bad_digest in (None, "abc", "g" * 64, "a" * 63):
            self.assertFalse(scanner.has_valid_readme_sha256({"readme_sha256": bad_digest}))
        self.assertTrue(scanner.has_valid_readme_sha256({"readme_sha256": "a" * 64}))

    def test_readme_hash_covers_complete_raw_bytes_not_truncated_decoded_text(self):
        raw_body = ("README café 🌱 " * 12).encode("utf-8")

        class ContextResponse(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, traceback):
                self.close()
                return False

        with patch.dict(scanner.CONFIG, {"readme_max_characters": 8}):
            with patch("scanner.urllib.request.urlopen", return_value=ContextResponse(raw_body)):
                text, url, filename, digest, size_bytes = scanner.fetch_raw_readme("example/project", "main")

        self.assertEqual(filename, "README.md")
        self.assertIn("raw.githubusercontent.com/example/project/main/README.md", url)
        self.assertEqual(len(text), 8)
        self.assertEqual(digest, hashlib.sha256(raw_body).hexdigest())
        self.assertEqual(size_bytes, len(raw_body))

    def test_readme_analysis_persists_full_raw_digest_and_size(self):
        raw_body = b"# billing and subscription payments"
        digest = hashlib.sha256(raw_body).hexdigest()
        record = {
            "full_name": "example/billing",
            "description": "SaaS subscription billing",
            "topics": ["payments", None, 7],
            "default_branch": "main",
            "pushed_at": "2026-12-16T00:00:00Z",
            "categories": [],
            "revenue_capabilities": [],
            "actual_revenue_verified": False,
        }
        with patch("scanner.fetch_raw_readme", return_value=(raw_body.decode(), "https://raw.example/README.md", "README.md", digest, len(raw_body))):
            result = scanner.analyze_readme(record)
        self.assertEqual(result["readme_sha256"], digest)
        self.assertEqual(result["readme_size_bytes"], len(raw_body))
        self.assertEqual(result["readme_status"], "FETCHED_AND_ANALYZED")
        self.assertEqual(result["analyzed_pushed_at"], record["pushed_at"])

    def test_search_plan_covers_metadata_readme_and_forks(self):
        config = json.loads((ROOT / "config/search_queries.json").read_text(encoding="utf-8"))
        combinations = sum(len(row["metadata_sorts"]) + len(row["readme_sorts"]) + len(row["fork_sorts"]) for row in config["queries"])
        self.assertEqual(len(config["queries"]), 33)
        self.assertEqual(combinations, 132)

    def test_supplemental_discovery_queries_are_broad_enough_for_known_categories(self):
        config = json.loads((ROOT / "config/search_queries.json").read_text(encoding="utf-8"))
        queries = config["queries"]
        laravel = next(row for row in queries if row["query"] == "Laravel ecommerce")
        hosting = next(row for row in queries if row["query"] == "Paymenter hosting")
        woo = next(row for row in queries if row["query"] == "WooCommerce marketplace")
        india = next(row for row in queries if row["query"] == "Razorpay")
        self.assertEqual(laravel["readme_query"], "Laravel ecommerce")
        self.assertEqual(hosting["readme_query"], "hosting billing")
        self.assertEqual(woo["readme_query"], "WooCommerce marketplace")
        self.assertEqual(india["readme_query"], "UPI payment India")


if __name__ == "__main__":
    unittest.main()
