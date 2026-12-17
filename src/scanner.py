#!/usr/bin/env python3
"""Discover and classify public GitHub repositories with revenue-related capabilities.

Safety: repository README files are downloaded as plain text only. Discovered code is
never imported, executed, installed, built, or deployed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from catalogue_storage import load_catalogue_rows, write_catalogue

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config/settings.json").read_text(encoding="utf-8"))
QUERY_CONFIG = json.loads((ROOT / "config/search_queries.json").read_text(encoding="utf-8"))
CATALOG_DIR = ROOT / "data/catalog"
REPORT_DIR = ROOT / "data/reports"
STATE_DIR = ROOT / "data/state"
JSONL_PATH = CATALOG_DIR / "repositories.jsonl"
CSV_PATH = CATALOG_DIR / "repositories.csv"
INDEX_PATH = CATALOG_DIR / "CATALOG_BY_CATEGORY.md"
STATE_PATH = STATE_DIR / "scan_state.json"

NOW = dt.datetime.now(dt.timezone.utc)
NOW_ISO = NOW.replace(microsecond=0).isoformat().replace("+00:00", "Z")
TODAY = NOW.date().isoformat()
CLASSIFICATION_VERSION = "2.3-workflow-template-collection-gated"
README_SIGNAL_MAX_CHARACTERS = 8000

# Categories are intentionally broad. A repository can belong to multiple categories.
CATEGORY_RULES: dict[str, dict[str, Any]] = {
    "ai_agents_automation": {"label": "AI Agents & Workflow Automation", "terms": ["ai agent", "agentic", "autonomous agent", "workflow automation", "automation platform", "task automation", "multi-agent", "agent framework", "business automation"]},
    "saas_billing": {"label": "SaaS & Subscription Businesses", "terms": ["saas", "subscription", "recurring billing", "subscription billing", "customer portal", "plans and pricing", "seat based", "license management"]},
    "usage_based_billing": {"label": "Usage-Based Billing & Metering", "terms": ["usage based", "usage-based", "metering", "metered billing", "token billing", "credit balance", "billable metrics", "consumption billing"]},
    "payment_infrastructure": {"label": "Payments, Checkout & Invoicing", "terms": ["payment gateway", "checkout", "payment processing", "invoice", "invoices", "invoicing", "accounting software", "razorpay", "stripe", "upi", "webhook payment", "payment link", "accounts receivable", "accounts payable"]},
    "affiliate_referral": {"label": "Affiliate, Referral & Partner Commissions", "terms": ["affiliate", "referral", "commission", "partner program", "affiliate tracking", "coupon tracking", "referral link", "revenue share"]},
    "lead_generation_sales": {"label": "Lead Generation, Prospecting & Sales", "terms": ["lead generation", "lead gen", "prospecting", "sales outreach", "cold email", "cold outreach", "lead qualification", "sales automation", "crm", "customer acquisition"]},
    "marketing_automation": {"label": "Marketing, CRM & Retention Automation", "terms": ["marketing automation", "email marketing", "email campaign", "newsletter campaign", "campaign management", "customer segmentation", "drip campaign", "marketing workflow", "customer engagement", "web analytics", "web-analytics", "web and product analytics", "website analytics", "product analytics", "conversion analytics", "revenue attribution", "conversion tracking", "customer feedback", "customer surveys", "survey platform", "experience management", "feedback collection"]},
    "content_automation": {"label": "Content Creation & Publishing Automation", "terms": ["youtube automation", "shorts", "video generator", "content automation", "social media automation", "auto publishing", "content generation", "text to video", "video generation"]},
    "content_monetization": {"label": "Content, Audience & Advertising Monetization", "terms": ["monetization", "ad revenue", "advertising revenue", "creator revenue", "sponsored content", "paid content", "premium content", "content subscription"]},
    "creator_membership": {"label": "Creator, Newsletter & Paid Memberships", "terms": ["paid membership", "membership", "paid newsletter", "newsletter subscription", "subscriber billing", "creator platform", "paywall", "premium newsletter"]},
    "ecommerce_marketplace": {"label": "E-commerce, D2C & Marketplaces", "terms": ["ecommerce", "e-commerce", "marketplace", "online store", "shopping cart", "product catalog", "orders", "storefront", "multi vendor", "checkout flow"]},
    "print_on_demand": {"label": "Print-on-Demand & Dropshipping", "terms": ["print on demand", "print-on-demand", "dropshipping", "printify", "gelato", "fulfillment partner", "supplier fulfillment", "order routing"]},
    "digital_products": {"label": "Digital Products & Delivery", "terms": ["digital product", "digital download", "file delivery", "license key delivery", "download store", "software license", "template marketplace", "digital goods"]},
    "api_developer_monetization": {"label": "Developer Tools, API & Software Monetization", "terms": ["api monetization", "api marketplace", "api billing", "developer platform", "usage api", "sdk billing", "meter api", "sell api access", "license key"]},
    "data_services": {"label": "Data Products, Enrichment & Research Services", "terms": ["data as a service", "data-as-a-service", "data enrichment", "web scraping", "scraper api", "lead data", "data marketplace", "business intelligence api"]},
    "trading_quant": {"label": "Algorithmic Trading & Quant Systems", "terms": ["trading bot", "algorithmic trading", "backtesting", "market making", "arbitrage", "grid trading", "dca bot", "exchange connector", "order book"]},
    "defi_finance": {"label": "DeFi, Crypto & On-Chain Finance", "terms": ["defi", "yield farming", "liquidity pool", "vault strategy", "staking rewards", "smart contract", "on-chain", "flash loan", "dex"]},
    "donations_fundraising": {"label": "Donations, Crowdfunding & Fundraising", "terms": ["donation", "donations", "fundraising", "crowdfunding", "donor management", "fundraiser", "campaign donations", "recurring donations"]},
    "booking_on_demand": {"label": "Booking, Reservation & On-Demand Services", "terms": ["booking platform", "appointment booking", "reservation", "service marketplace", "on demand", "on-demand", "rental platform", "provider marketplace"]},
    "education_training": {"label": "Education, Courses & Training Monetization", "terms": ["online course", "course platform", "learning management", "lms", "paid course", "training platform", "course marketplace", "student subscription"]},
    "hosting_infrastructure": {"label": "Hosting, Cloud & Infrastructure Services", "terms": ["hosting platform", "cloud hosting", "infrastructure as a service", "compute billing", "gpu billing", "server provisioning", "managed hosting", "cloud platform"]},
    "business_automation": {"label": "Business Operations & Revenue Enablers", "terms": ["business automation", "order fulfillment", "inventory management", "erp", "workflow engine", "invoice automation", "operations automation", "supply chain", "customer support", "customer service", "live chat", "helpdesk", "support inbox", "accounting", "bookkeeping"]},
    "games_ad_monetization": {"label": "Games, Apps & In-App Monetization", "terms": ["in-app purchase", "game monetization", "ad mediation", "mobile ads", "game server", "app subscription", "virtual goods", "in app billing"]},
    "freelance_services": {"label": "Freelance, Gig & Service Marketplaces", "terms": ["freelance marketplace", "gig marketplace", "service marketplace", "escrow", "freelancer platform", "hire professionals", "task marketplace", "gig platform"]},
    "open_source_funding": {"label": "Open-Source Sponsorship, Grants & Maintainer Funding", "terms": ["github sponsors", "open source sponsorship", "sponsorship", "sponsors", "maintainer funding", "open source funding", "donation button", "grants"]},
    "bounty_rewards": {"label": "Bug Bounties, Bounty & Reward Platforms", "terms": ["bug bounty", "bounty platform", "security bounty", "bounty program", "issue bounty", "code bounty", "cash rewards", "reward marketplace"]}
}

# Phrase groups that indicate money flow or monetisation rather than generic software alone.
DIRECT_MONEY_TERMS = [
    "payment", "checkout", "billing", "subscription", "invoice", "donation", "affiliate",
    "commission", "marketplace", "ecommerce", "e-commerce", "online store", "sell", "sales",
    "monetization", "monetisation", "paid membership", "paywall", "payout", "order fulfillment",
    "digital product", "print on demand", "dropshipping", "revenue share", "merchant of record",
    "sponsorship", "github sponsors", "grant", "bounty", "freelance marketplace", "gig marketplace", "escrow"
]
ACQUISITION_TERMS = [
    "lead generation", "prospecting", "outreach", "crm", "customer acquisition", "email campaign",
    "marketing automation", "social media automation", "audience growth", "newsletter", "content marketing", "conversion tracking", "revenue attribution", "customer research", "customer feedback"
]
TRADING_TERMS = ["trading bot", "algorithmic trading", "market making", "arbitrage", "yield farming", "liquidity pool", "staking"]
AUTOMATION_TERMS = ["automation", "automated", "workflow", "agent", "bot", "scheduler", "cron", "webhook", "background worker", "pipeline", "integration"]
# Revenue claims require explicit monetary/revenue context. Generic references to profit,
# earnings, GMV or trading volume are not sufficient and create false positives.
REVENUE_CLAIM_TERMS = [
    "we generated", "generated $", "generated revenue", "monthly recurring revenue",
    "mrr", "arr", "revenue generated", "customers pay", "net profit of $",
    "gross profit of $", "profit of $", "earned $", "made $",
    "annual recurring revenue", "monthly revenue of $"
]

CSV_FIELDS = [
    "repository_id", "full_name", "url", "description", "primary_language", "license_spdx",
    "license_name", "license_review", "stars", "forks", "open_issues", "created_at", "updated_at",
    "pushed_at", "default_branch", "archived", "disabled", "is_fork", "parent_full_name", "topics", "categories", "category_labels",
    "repository_type", "repository_type_reason", "repository_lifecycle_state", "superseded_by_repository_id", "revenue_relevance", "revenue_relevance_score", "classification_confidence", "automation_level",
    "revenue_signal_categories", "revenue_signal_terms", "classification_version",
    "revenue_capabilities", "business_model_candidates", "evidence_status", "actual_revenue_verified", "net_profit_verified",
    "revenue_capability_summary", "research_evidence_note", "research_caveat", "actual_revenue_verified_reason",
    "revenue_claims_detected", "readme_status", "readme_url", "readme_sha256", "readme_size_bytes", "readme_analyzed_at",
    "evidence_excerpts", "search_discovery_queries", "first_discovered_at", "last_seen_at", "verification_gaps"
]


def compact(value: Any, limit: int = 1000) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    return text[:limit]


def parse_dt(value: str | None) -> dt.datetime | None:
    if not value:
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def age_days(value: str | None) -> int | None:
    parsed = parse_dt(value)
    if not parsed:
        return None
    return max(0, (NOW - parsed).days)


def match_terms(text: str, terms: list[str]) -> list[str]:
    lowered = text.lower()
    found = []
    for term in terms:
        needle = term.lower()
        # Short acronyms/labels need token boundaries (e.g. "defi" must not match "define").
        # Longer terms retain substring matching so plural forms such as "invoices" still match "invoice".
        if len(needle) <= 4 and " " not in needle and "-" not in needle:
            pattern = r"(?<![a-z0-9_])" + re.escape(needle) + r"(?![a-z0-9_])"
            if re.search(pattern, lowered):
                found.append(term)
        elif needle in lowered:
            found.append(term)
    return found


# API Evangelist repository READMEs explicitly disclose that they are third-party
# profiles of another company's API surface, not the API operator or executable product.
THIRD_PARTY_API_PROFILE_PATTERNS = [
    r"API-EVANGELIST-PROVENANCE:BEGIN",
    r"\bthis is not our api\b",
    r"\bindependent, third[- ]party profile of a company'?s\b",
    r"\bwe profile this api;?\s*we do not operate it\b",
]

# Repositories whose primary artifacts are importable n8n workflow JSON files are
# reusable templates, not the workflow runtime or an independently deployable service.
# Keep this narrow: an actual workflow engine must remain a software candidate.
WORKFLOW_TEMPLATE_COLLECTION_PATTERNS = [
    r"\bcollection of \d+ (?:production[- ]style )?n8n (?:automations|workflows)\b",
    r"\beach workflow lives in its own folder as a ready[- ]to[- ]import json file\b",
    r"\bready[- ]to[- ]import n8n workflow templates?\b",
]

REFERENCE_OR_DIRECTORY_PATTERNS = [
    r"\bawesome[- ](?:list|collection|plugins|prompts|skills)\b",
    r"\bcurated (?:list|collection|directory) of\b",
    r"\b(?:a|the) list of (?:free |open[- ]source |public |awesome )?(?:tools|resources|projects|apis|repositories|repos|services|websites)\b",
    r"\bcollection of (?:projects|tools|resources|repos|repositories|apis)\b",
    r"\bpublic apis\b",
    r"\bdeveloper setups?, gear, software and configs\b",
    r"\bworkflows? catalog\b",
    r"\bresource directory\b",
    r"\bperiodic table of code\b",
    r"\bofficial .{0,60}plugins for (?:popular )?(?:developer tools|developers)\b",
    r"\beach plugin is a standalone directory\b",
]
OPPORTUNITY_DIRECTORY_PATTERNS = [
    r"\b(?:daily |weekly |regularly )?updated list of (?:tech company )?(?:oas?|internships|interview (?:questions|problems)|job listings|job postings|online assessments)\b",
    r"\b(?:collection|list|directory|tracker|repository|repo|README) of (?:[^.\n]{0,100}\b)?(?:internships|interview (?:questions|problems)|online assessments|job listings|job postings|remote job opportunities|new[- ]grad jobs|open roles)\b",
    r"\b(?:summer|fall|spring|winter)[\s-]*20\d{2}[\s-]*internships\b",
    r"\binterview questions and problems\b",
    r"\b(?:new[- ]grad|entry[- ]level) (?:full[- ]time )?(?:jobs|positions|roles|opportunities)\b",
    r"\bremote job opportunities\b",
    r"\bREADME collection of remote job opportunities\b",
    r"\bjob repository (?:is|for) (?:sharing|listing|tracking|discovering)\b",
]
SECURITY_RESEARCH_PATTERNS = [
    r"\bpoc auto collect\b",
    r"\bproof[- ]of[- ]concept (?:exploit|exploits|collection|repository)\b",
    r"\breproduce (?:known )?(?:defi )?hacked incidents\b",
    r"\b(?:exploit|vulnerability) poc collection\b",
    r"\bsecurity research (?:collection|archive|lab)\b",
]
EXCLUDED_REFERENCE_TYPES = {
    "WORKFLOW_TEMPLATE_COLLECTION",
    "THIRD_PARTY_API_PROFILE",
    "REFERENCE_OR_RESOURCE_DIRECTORY",
    "OPPORTUNITY_DIRECTORY",
    "SECURITY_RESEARCH_COLLECTION",
}


def classify_repository_type(text: str, full_name: str = "") -> tuple[str, str | None]:
    """Identify repository collections that are useful references, not commercial software products."""
    lowered = text.lower()
    slug = (full_name.rsplit("/", 1)[-1] if full_name else "").lower().replace("_", "-")
    # A profile can repeat the upstream product's commercial description. Provenance
    # disclosures take precedence over those quoted product capabilities.
    if any(re.search(pattern, lowered) for pattern in THIRD_PARTY_API_PROFILE_PATTERNS):
        return "THIRD_PARTY_API_PROFILE", "README provenance explicitly identifies this as a third-party API profile, not the API operator or product."
    if any(re.search(pattern, lowered) for pattern in WORKFLOW_TEMPLATE_COLLECTION_PATTERNS):
        return "WORKFLOW_TEMPLATE_COLLECTION", "Repository primarily distributes importable third-party workflow templates; it is not the workflow runtime."
    if any(re.search(pattern, lowered) for pattern in SECURITY_RESEARCH_PATTERNS):
        return "SECURITY_RESEARCH_COLLECTION", "Repository primarily collects exploit/incident reproduction material, not a revenue product."
    if any(re.search(pattern, lowered) for pattern in OPPORTUNITY_DIRECTORY_PATTERNS):
        return "OPPORTUNITY_DIRECTORY", "Repository primarily indexes jobs, internships or interview opportunities."
    if slug == "awesome" or slug.startswith("awesome-") or slug in {
        "free-for-dev", "public-apis", "awesome-uses", "dev-resources",
        "founders-kit", "n8nworkflows.xyz"
    } or any(re.search(pattern, lowered) for pattern in REFERENCE_OR_DIRECTORY_PATTERNS):
        return "REFERENCE_OR_RESOURCE_DIRECTORY", "Repository primarily curates or indexes third-party resources, tools, projects or workflows."
    return "SOFTWARE_OR_INFRASTRUCTURE_PROJECT", None


def apply_repository_type(classification: dict[str, Any], text: str, full_name: str = "") -> dict[str, Any]:
    """Apply a repository-type gate after keyword classification to prevent index/list false positives."""
    result = dict(classification)
    repo_type, reason = classify_repository_type(text, full_name)
    result["repository_type"] = repo_type
    result["repository_type_reason"] = reason
    if repo_type in EXCLUDED_REFERENCE_TYPES:
        result["revenue_relevance"] = "REFERENCE_OR_RESOURCE_DIRECTORY"
        result["revenue_relevance_score"] = min(int(result.get("revenue_relevance_score") or 0), int(CONFIG["minimum_revenue_relevance_score"]) - 1)
        result["classification_confidence"] = "TYPE_FILTERED_REFERENCE_COLLECTION"
        result["business_model_candidates"] = []
    return result


def is_unclassified_repository_type(record: dict[str, Any]) -> bool:
    """True when repository type is missing and must not be promoted to the shortlist."""
    return record.get("repository_type") in (None, "", "UNKNOWN")


def is_metadata_candidate_eligible(record: dict[str, Any]) -> bool:
    """Return true for a metadata/overview lead that still requires README verification."""
    if record.get("repository_type") != "SOFTWARE_OR_INFRASTRUCTURE_PROJECT":
        return False
    if record.get("repository_lifecycle_state") == "SUPERSEDED_NAME_REUSE":
        return False
    if record.get("revenue_relevance") in ("REFERENCE_OR_RESOURCE_DIRECTORY", "REVIEW_REQUIRED"):
        return False
    return int(record.get("revenue_relevance_score") or 0) >= int(CONFIG["minimum_revenue_relevance_score"])


def is_rankable_candidate(record: dict[str, Any]) -> bool:
    """Only current, raw-byte-verified README classifications enter the public candidate shortlist."""
    if not is_metadata_candidate_eligible(record):
        return False
    if record.get("readme_status") != "FETCHED_AND_ANALYZED":
        return False
    if not has_valid_readme_sha256(record):
        return False
    if record.get("classification_version") != CLASSIFICATION_VERSION:
        return False
    if record.get("pushed_at") and record.get("analyzed_pushed_at") != record.get("pushed_at"):
        return False
    return True


def extract_readme_signal_text(text: str, max_characters: int = README_SIGNAL_MAX_CHARACTERS) -> str:
    """Extract concise README overview/features, excluding long tables, code and catalog rows."""
    output: list[str] = []
    total = 0
    in_fence = False
    in_html_table = False
    for raw_line in (text or "")[:50000].splitlines():
        line = raw_line.strip()
        if line.startswith("```") or line.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.search(r"<table\b", line, flags=re.IGNORECASE):
            in_html_table = True
        if in_html_table:
            if re.search(r"</table>", line, flags=re.IGNORECASE):
                in_html_table = False
            continue
        # GitHub README badges (especially Sponsor shields) are not product capability evidence.
        # Remove linked Markdown/HTML image badges while retaining substantive funding prose.
        line = re.sub(r"\[!\[[^]]*\]\([^)]*\)\]\([^)]*\)", " ", line)
        line = re.sub(r"!\[[^]]*\]\([^)]*\)", " ", line)
        line = re.sub(r"<a\b[^>]*>\s*<img\b[^>]*>\s*</a>", " ", line, flags=re.IGNORECASE)
        line = re.sub(r"<img\b[^>]*>", " ", line, flags=re.IGNORECASE)
        line = re.sub(r"https?://img\.shields\.io/\S+", " ", line, flags=re.IGNORECASE)
        line = line.strip()
        if not line:
            if output and output[-1] != "":
                output.append("")
            continue
        if line.startswith("|") or re.match(r"^[-| :]+$", line):
            continue
        if re.match(r"^!?\[[^]]*\]\([^)]*\)$", line):
            continue
        if len(line) > 1200:
            line = line[:1200]
        remaining = max_characters - total
        if remaining <= 0:
            break
        line = line[:remaining]
        output.append(line)
        total += len(line) + 1
    return "\n".join(output).strip()


def classify_text(text: str, signal_text: str | None = None) -> dict[str, Any]:
    """Tag the full text, but calculate commercial relevance from concise core evidence only."""
    lowered = text.lower()
    signal_lowered = (signal_text if signal_text is not None else text).lower()
    category_matches: dict[str, list[str]] = {}
    signal_category_matches: dict[str, list[str]] = {}
    for key, rule in CATEGORY_RULES.items():
        found = match_terms(lowered, rule["terms"])
        if found:
            category_matches[key] = found
        signal_found = match_terms(signal_lowered, rule["terms"])
        if signal_found:
            signal_category_matches[key] = signal_found

    direct = match_terms(signal_lowered, DIRECT_MONEY_TERMS)
    acquisition = match_terms(signal_lowered, ACQUISITION_TERMS)
    trading = match_terms(signal_lowered, TRADING_TERMS)
    automation = match_terms(signal_lowered, AUTOMATION_TERMS)
    claims = match_terms(signal_lowered, REVENUE_CLAIM_TERMS)

    # Full README tables can mention products unrelated to this repository.
    # Only metadata + overview/features signals contribute to the relevance score.
    score = min(95, len(signal_category_matches) * 8 + min(len(direct), 6) * 5 + min(len(acquisition), 4) * 3 + min(len(trading), 3) * 4 + min(len(automation), 4) * 2)
    if any(k in signal_category_matches for k in ("payment_infrastructure", "saas_billing", "usage_based_billing", "affiliate_referral", "ecommerce_marketplace", "digital_products", "creator_membership", "donations_fundraising", "open_source_funding", "bounty_rewards", "freelance_services")):
        score = min(95, score + 8)

    if score >= 65:
        confidence = "HIGH_RULE_SIGNAL"
    elif score >= 35:
        confidence = "MEDIUM_RULE_SIGNAL"
    elif score >= CONFIG["minimum_revenue_relevance_score"]:
        confidence = "LOW_RULE_SIGNAL"
    else:
        confidence = "INSUFFICIENT_SIGNAL"

    if any(k in signal_category_matches for k in ("payment_infrastructure", "saas_billing", "usage_based_billing", "affiliate_referral", "ecommerce_marketplace", "digital_products", "creator_membership", "donations_fundraising", "games_ad_monetization", "open_source_funding", "bounty_rewards", "freelance_services")):
        relevance = "DIRECT_MONETIZATION"
    elif trading:
        relevance = "SPECULATIVE_FINANCIAL_ACTIVITY"
    elif acquisition:
        relevance = "CUSTOMER_ACQUISITION_AND_CONVERSION"
    elif any(k in signal_category_matches for k in ("business_automation", "ai_agents_automation", "hosting_infrastructure", "api_developer_monetization", "data_services")):
        relevance = "REVENUE_ENABLING_INFRASTRUCTURE"
    elif any(k in signal_category_matches for k in ("content_automation", "content_monetization", "marketing_automation", "education_training")):
        relevance = "AUDIENCE_OR_DEMAND_GENERATION"
    else:
        relevance = "REVIEW_REQUIRED"

    if len(automation) >= 3 or ("ai_agents_automation" in signal_category_matches and len(automation) >= 1):
        automation_level = "HIGH_DOCUMENTED_AUTOMATION_SIGNAL"
    elif automation:
        automation_level = "SOME_AUTOMATION_SIGNAL"
    else:
        automation_level = "MANUAL_OR_UNCLEAR"

    capability_terms = sorted(set(direct + acquisition + trading + automation))
    business_models: list[str] = []
    model_map = [
        ("affiliate_commissions", "affiliate_referral"),
        ("subscription_or_saas", "saas_billing"),
        ("usage_based_api_or_ai_billing", "usage_based_billing"),
        ("product_or_marketplace_sales", "ecommerce_marketplace"),
        ("digital_product_sales", "digital_products"),
        ("paid_content_or_membership", "creator_membership"),
        ("lead_generation_or_b2b_services", "lead_generation_sales"),
        ("marketing_or_audience_monetization", "marketing_automation"),
        ("content_and_advertising", "content_monetization"),
        ("payments_and_financial_infrastructure", "payment_infrastructure"),
        ("trading_or_defi_activity", "trading_quant"),
        ("donations_or_fundraising", "donations_fundraising"),
        ("booking_or_service_marketplace", "booking_on_demand"),
        ("data_or_research_services", "data_services"),
        ("hosting_or_compute_services", "hosting_infrastructure"),
        ("education_and_training", "education_training"),
        ("freelance_or_gig_commissions", "freelance_services"),
        ("open_source_sponsorship_or_grants", "open_source_funding"),
        ("bounty_or_security_rewards", "bounty_rewards")
    ]
    for model, category in model_map:
        if category in signal_category_matches:
            business_models.append(model)

    return {
        "categories": sorted(category_matches),
        "category_labels": [CATEGORY_RULES[k]["label"] for k in sorted(category_matches)],
        "category_match_terms": category_matches,
        "revenue_signal_categories": sorted(signal_category_matches),
        "revenue_signal_terms": capability_terms[:40],
        "revenue_relevance": relevance,
        "revenue_relevance_score": score,
        "classification_confidence": confidence,
        "automation_level": automation_level,
        "revenue_capabilities": capability_terms[:40],
        "business_model_candidates": sorted(set(business_models)),
        "revenue_claims_detected": claims,
    }


def license_review(license_obj: Any) -> str:
    if not license_obj:
        return "NO_LICENSE_DECLARED_REVIEW_REQUIRED"
    if isinstance(license_obj, dict):
        spdx = (license_obj.get("spdx_id") or "").upper()
        key = (license_obj.get("key") or "").lower()
        name = (license_obj.get("name") or "").lower()
    else:
        spdx, key, name = str(license_obj).upper(), "", str(license_obj).lower()
    combined = f"{spdx} {key} {name}"
    if any(x in combined for x in ("MIT", "APACHE-2.0", "BSD-2", "BSD-3", "ISC", "0BSD", "UNLICENSE")):
        return "PERMISSIVE_LICENSE_STILL_REVIEW_NOT_LEGAL_ADVICE"
    if any(x in combined for x in ("GPL", "AGPL", "LGPL", "MPL", "EUPL")):
        return "RECIPROCAL_LICENSE_OBLIGATIONS_REVIEW_REQUIRED"
    if any(x in combined for x in ("BUSL", "BUSINESS SOURCE", "FAIR", "SUSTAINABLE USE", "COMMERCIAL")):
        return "SOURCE_AVAILABLE_OR_COMMERCIAL_RESTRICTIONS_REVIEW_REQUIRED"
    return "LICENSE_TERMS_REQUIRE_HUMAN_REVIEW"


def normalise_topics(value: Any) -> list[str]:
    """Return a stable string-only topic list from imperfect GitHub API data."""
    if not isinstance(value, (list, tuple, set)):
        return []
    return sorted({topic.strip() for topic in value if isinstance(topic, str) and topic.strip()})


def repository_record(item: dict[str, Any], query: str, sort: str, scope: str = "metadata") -> dict[str, Any]:
    full_name = item.get("full_name") or ""
    license_obj = item.get("license") or {}
    license_name = license_obj.get("name") if isinstance(license_obj, dict) else str(license_obj or "")
    text_parts = [
        full_name,
        item.get("name"),
        item.get("description"),
        " ".join(normalise_topics(item.get("topics"))),
        license_name,
    ]
    # GitHub Search results can contain null license names and malformed topic entries.
    # Keep only actual strings so a single incomplete repository cannot abort a query.
    base_text = " ".join(part.strip() for part in text_parts if isinstance(part, str) and part.strip())
    classification = apply_repository_type(classify_text(base_text), base_text, full_name)
    repo_id = str(item.get("id") or "")
    return {
        "schema_version": "1.0",
        "repository_id": repo_id,
        "full_name": full_name,
        "repository_lifecycle_state": "ACTIVE",
        "url": item.get("html_url") or f"https://github.com/{full_name}",
        "description": compact(item.get("description"), 1200),
        "primary_language": item.get("language"),
        "license_spdx": (license_obj.get("spdx_id") if isinstance(license_obj, dict) else None),
        "license_name": (license_obj.get("name") if isinstance(license_obj, dict) else None),
        "license_review": license_review(license_obj),
        "stars": int(item.get("stargazers_count") or 0),
        "forks": int(item.get("forks_count") or 0),
        "open_issues": int(item.get("open_issues_count") or 0),
        "created_at": item.get("created_at"),
        "updated_at": item.get("updated_at"),
        "pushed_at": item.get("pushed_at"),
        "default_branch": item.get("default_branch") or "main",
        "archived": bool(item.get("archived")),
        "disabled": bool(item.get("disabled")),
        "visibility": item.get("visibility") or "public",
        "is_fork": bool(item.get("fork")),
        "parent_full_name": (item.get("parent") or {}).get("full_name") if isinstance(item.get("parent"), dict) else None,
        "topics": normalise_topics(item.get("topics")),
        **classification,
        "evidence_status": (
            "REFERENCE_CONTENT_ONLY"
            if classification.get("repository_type") in EXCLUDED_REFERENCE_TYPES
            else "CAPABILITY_DOCUMENTED_METADATA_ONLY"
        ),
        "actual_revenue_verified": False,
        "net_profit_verified": False,
        "readme_status": "NOT_ATTEMPTED",
        "readme_url": None,
        "readme_sha256": None,
        "readme_size_bytes": None,
        "readme_analyzed_at": None,
        "analyzed_pushed_at": None,
        "evidence_excerpts": [],
        "search_discovery_queries": [f"{query} [sort:{sort}; scope:{scope}]"],
        "first_discovered_at": NOW_ISO,
        "last_seen_at": NOW_ISO,
        "last_scan_at": NOW_ISO,
        "verification_gaps": [
            "Repository README/source code has not been independently audited by this scanner.",
            "Actual customer payments and settled revenue have not been verified.",
            "Net profit, refunds, costs and chargebacks have not been verified.",
            "Deployment, security, platform policy and commercial license fit require human review."
        ]
    }


def merge_record(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    merged = dict(old)
    same_pushed_revision = bool(old.get("pushed_at") and old.get("pushed_at") == new.get("pushed_at"))
    readme_fields = {"readme_status", "readme_url", "readme_sha256", "readme_size_bytes", "readme_analyzed_at", "analyzed_pushed_at", "evidence_excerpts", "evidence_status"}
    for key, value in new.items():
        if key == "first_discovered_at":
            continue
        if same_pushed_revision and key in readme_fields:
            continue
        if value not in (None, "", [], {}):
            merged[key] = value

    # Classification is additive, except that an explicit non-product type exclusion is a hard gate.
    if same_pushed_revision:
        old_excluded = old.get("repository_type") in EXCLUDED_REFERENCE_TYPES
        new_excluded = new.get("repository_type") in EXCLUDED_REFERENCE_TYPES

        merged["categories"] = sorted(set(old.get("categories", [])) | set(new.get("categories", [])))
        merged["category_labels"] = sorted(set(old.get("category_labels", [])) | set(new.get("category_labels", [])))
        merged["revenue_capabilities"] = sorted(set(old.get("revenue_capabilities", [])) | set(new.get("revenue_capabilities", [])))
        merged["revenue_signal_categories"] = sorted(set(old.get("revenue_signal_categories", [])) | set(new.get("revenue_signal_categories", [])))
        merged["revenue_signal_terms"] = sorted(set(old.get("revenue_signal_terms", [])) | set(new.get("revenue_signal_terms", [])))
        merged["revenue_claims_detected"] = sorted(set(old.get("revenue_claims_detected", [])) | set(new.get("revenue_claims_detected", [])))
        merged["category_match_terms"] = {**old.get("category_match_terms", {}), **new.get("category_match_terms", {})}

        if old_excluded or new_excluded:
            # Preserve a README-confirmed exclusion, or accept a new metadata-level exclusion.
            exclusion_source = old if old_excluded else new
            merged["repository_type"] = exclusion_source.get("repository_type")
            merged["repository_type_reason"] = exclusion_source.get("repository_type_reason")
            merged["revenue_relevance"] = "REFERENCE_OR_RESOURCE_DIRECTORY"
            merged["revenue_relevance_score"] = min(
                int(exclusion_source.get("revenue_relevance_score") or 0),
                int(CONFIG["minimum_revenue_relevance_score"]) - 1
            )
            merged["classification_confidence"] = "TYPE_FILTERED_REFERENCE_COLLECTION"
            merged["business_model_candidates"] = []
            if new_excluded and not old_excluded and new.get("evidence_status"):
                merged["evidence_status"] = new["evidence_status"]
        else:
            old_score = int(old.get("revenue_relevance_score") or 0)
            new_score = int(new.get("revenue_relevance_score") or 0)
            merged["revenue_relevance_score"] = max(old_score, new_score)
            merged["business_model_candidates"] = sorted(set(old.get("business_model_candidates", [])) | set(new.get("business_model_candidates", [])))
            if old_score >= new_score:
                for key in ("revenue_relevance", "classification_confidence", "automation_level"):
                    merged[key] = old.get(key) or new.get(key)
    merged["first_discovered_at"] = old.get("first_discovered_at") or new.get("first_discovered_at")
    merged["search_discovery_queries"] = sorted(set((old.get("search_discovery_queries") or []) + (new.get("search_discovery_queries") or [])))[:100]
    merged["last_seen_at"] = NOW_ISO
    # If repository HEAD changed, README must be re-analysed, but old evidence remains in git history.
    if old.get("pushed_at") and new.get("pushed_at") and old.get("pushed_at") != new.get("pushed_at"):
        merged["readme_status"] = "NOT_ATTEMPTED"
        merged["readme_analyzed_at"] = None
        merged["analyzed_pushed_at"] = None
        merged["readme_sha256"] = None
        merged["readme_size_bytes"] = None
        merged["evidence_excerpts"] = []
        merged["evidence_status"] = "CAPABILITY_DOCUMENTED_METADATA_ONLY"
    # Never let the automated classifier convert a candidate into revenue-verified status.
    merged["actual_revenue_verified"] = bool(old.get("actual_revenue_verified", False))
    merged["net_profit_verified"] = bool(old.get("net_profit_verified", False))
    merged["human_verification_record"] = old.get("human_verification_record")
    return merged


def request_json(url: str, token: str, retries: int) -> dict[str, Any]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": CONFIG["github_api_version"],
        "User-Agent": CONFIG["user_agent"]
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=35) as response:
                body = response.read()
                return json.loads(body.decode("utf-8"))
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code not in (403, 429, 500, 502, 503, 504):
                raise RuntimeError(f"GitHub API returned HTTP {exc.code}: {url}") from exc
            retry_after = exc.headers.get("Retry-After")
            remaining = exc.headers.get("X-RateLimit-Remaining")
            reset = exc.headers.get("X-RateLimit-Reset")
            if retry_after:
                wait = int(retry_after)
            elif remaining == "0" and reset:
                wait = max(1, int(reset) - int(time.time()) + 2)
            elif exc.code in (403, 429):
                # GitHub says wait at least one minute when a secondary limit has no Retry-After header.
                wait = min(900, 60 * (2 ** attempt))
            else:
                wait = min(90, 2 ** (attempt + 2))
            if attempt >= retries:
                break
            print(f"[WARN] HTTP {exc.code}; waiting {wait}s before retry", file=sys.stderr)
            time.sleep(wait)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = exc
            if attempt >= retries:
                break
            time.sleep(min(30, 2 ** (attempt + 1)))
    raise RuntimeError(f"Request failed after retries: {url}; {last_error}")


def search_repositories(token: str, query: str, sort: str, pages: int, interval: float) -> tuple[list[dict[str, Any]], int]:
    results: list[dict[str, Any]] = []
    total_count = 0
    for page in range(1, pages + 1):
        params = urllib.parse.urlencode({"q": query, "sort": sort, "order": "desc", "per_page": 100, "page": page})
        url = f"{CONFIG['github_api_base']}/search/repositories?{params}"
        payload = request_json(url, token, int(CONFIG["search_max_retries"]))
        total_count = max(total_count, int(payload.get("total_count") or 0))
        items = payload.get("items") or []
        results.extend(items)
        print(f"[SEARCH] q={query!r} sort={sort} page={page} got={len(items)} total={total_count}")
        if len(items) < 100:
            break
        if interval > 0:
            time.sleep(interval)
    return results, total_count


def fetch_raw_readme(full_name: str, branch: str) -> tuple[str | None, str | None, str | None, str | None, int | None]:
    """Fetch README text for analysis while hashing the complete raw response bytes.

    Only a bounded decoded prefix is retained for classification, but every response
    byte is streamed through SHA-256 so the digest represents the complete file.
    """
    safe_branch = urllib.parse.quote(branch or "main", safe="/")
    candidates = ["README.md", "readme.md", "README.rst", "README", "Readme.md"]
    headers = {"User-Agent": CONFIG["user_agent"], "Accept": "text/plain"}
    prefix_limit = int(CONFIG["readme_max_characters"]) * 4
    chunk_size = 64 * 1024
    for filename in candidates:
        url = f"https://raw.githubusercontent.com/{full_name}/{safe_branch}/{filename}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=25) as response:
                digest = hashlib.sha256()
                prefix = bytearray()
                total_bytes = 0
                while True:
                    chunk = response.read(chunk_size)
                    if not chunk:
                        break
                    digest.update(chunk)
                    total_bytes += len(chunk)
                    remaining = prefix_limit - len(prefix)
                    if remaining > 0:
                        prefix.extend(chunk[:remaining])
                content = bytes(prefix).decode("utf-8", errors="replace")[:int(CONFIG["readme_max_characters"])]
                return content, url, filename, digest.hexdigest(), total_bytes
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 400):
                continue
            if exc.code in (403, 429):
                time.sleep(3)
                continue
        except (urllib.error.URLError, TimeoutError):
            continue
    return None, None, None, None, None


def evidence_excerpts(text: str, matched_terms: list[str], max_items: int = 8) -> list[dict[str, str]]:
    excerpts: list[dict[str, str]] = []
    seen: set[str] = set()
    lower = text.lower()
    terms = sorted(set(matched_terms), key=lambda s: (-len(s), s))
    for term in terms:
        pos = lower.find(term.lower())
        if pos < 0:
            continue
        start = max(0, pos - 140)
        end = min(len(text), pos + len(term) + 180)
        snippet = compact(text[start:end], int(CONFIG["evidence_excerpt_max_characters"]))
        fingerprint = snippet.lower()
        if fingerprint in seen:
            continue
        seen.add(fingerprint)
        excerpts.append({"matched_term": term, "excerpt": snippet})
        if len(excerpts) >= max_items:
            break
    return excerpts


def read_catalog() -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    # A manifest-backed catalogue is authoritative and fully integrity-checked.
    # Only when no manifest exists do we read the one-time legacy JSONL source.
    for row in load_catalogue_rows(JSONL_PATH.parent, JSONL_PATH):
        # Backfill explicit conservative verification fields for records created
        # before the schema carried net-profit status.
        row.setdefault("actual_revenue_verified", False)
        row.setdefault("net_profit_verified", False)
        key = str(row.get("repository_id") or row.get("full_name", "")).lower()
        if key:
            records[key] = row
    return records

def has_valid_readme_sha256(record: dict[str, Any]) -> bool:
    """A README is integrity-verified only when a full SHA-256 hex digest exists."""
    digest = record.get("readme_sha256")
    return isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest) is not None


def needs_readme_hash_analysis(record: dict[str, Any]) -> bool:
    """Return true when a README is absent, stale, or lacks a complete raw-byte SHA-256."""
    if record.get("readme_status") in (None, "NOT_ATTEMPTED"):
        return True
    if record.get("pushed_at") and record.get("analyzed_pushed_at") != record.get("pushed_at"):
        return True
    return record.get("readme_status") == "FETCHED_AND_ANALYZED" and not has_valid_readme_sha256(record)


def needs_readme_classification_refresh(record: dict[str, Any]) -> bool:
    """True for hash-verified READMEs whose score still uses the pre-overview classifier."""
    return (
        record.get("readme_status") == "FETCHED_AND_ANALYZED"
        and has_valid_readme_sha256(record)
        and not is_unclassified_repository_type(record)
        and record.get("classification_version") != CLASSIFICATION_VERSION
    )


def needs_readme_analysis(record: dict[str, Any]) -> bool:
    """Return true when hashing, type review, or versioned classification refresh is required."""
    if needs_readme_hash_analysis(record):
        return True
    if record.get("readme_status") == "FETCHED_AND_ANALYZED" and is_unclassified_repository_type(record):
        return True
    return needs_readme_classification_refresh(record)


def readme_backlog_sort_key(record: dict[str, Any]) -> tuple[int, int, int, str, int]:
    """Prioritize unknown types, then candidate-quality refreshes, then oldest records."""
    type_priority = 0 if is_unclassified_repository_type(record) else 1
    candidate_priority = 0 if is_metadata_candidate_eligible(record) else 1
    return (
        type_priority,
        candidate_priority,
        -int(record.get("revenue_relevance_score") or 0),
        record.get("first_discovered_at") or "",
        -int(record.get("stars") or 0),
    )


def reconcile_repository_name_reuse(records: dict[str, dict[str, Any]]) -> None:
    """Keep immutable repository IDs, but exclude older identities when an owner/name is reused."""
    by_name: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for key, row in records.items():
        name = str(row.get("full_name") or "").strip().lower()
        if name:
            by_name.setdefault(name, []).append((key, row))

    for name, entries in by_name.items():
        identities = {str(row.get("repository_id") or key) for key, row in entries}
        if len(identities) < 2:
            continue

        def recency(pair: tuple[str, dict[str, Any]]) -> tuple[dt.datetime, dt.datetime, str]:
            key, row = pair
            created = parse_dt(row.get("created_at")) or dt.datetime.min.replace(tzinfo=dt.timezone.utc)
            updated = parse_dt(row.get("updated_at")) or parse_dt(row.get("last_seen_at")) or created
            return (created, updated, str(row.get("repository_id") or key))

        active_key, active = max(entries, key=recency)
        active_id = str(active.get("repository_id") or active_key)
        active["repository_lifecycle_state"] = "ACTIVE"
        active.pop("superseded_by_repository_id", None)
        for key, row in entries:
            if key == active_key:
                continue
            row["repository_lifecycle_state"] = "SUPERSEDED_NAME_REUSE"
            row["superseded_by_repository_id"] = active_id
            note = (
                f"GitHub owner/name {name} was recreated under repository ID {active_id}; "
                "this older repository identity is retained for history but excluded from current candidate ranking."
            )
            gaps = list(row.get("verification_gaps") or [])
            if note not in gaps:
                gaps.append(note)
            row["verification_gaps"] = gaps


def analyze_readme(record: dict[str, Any]) -> dict[str, Any]:
    text, url, _filename, digest, size_bytes = fetch_raw_readme(record["full_name"], record.get("default_branch") or "main")
    result = dict(record)
    result["readme_analyzed_at"] = NOW_ISO
    result["analyzed_pushed_at"] = record.get("pushed_at")
    if text is None:
        result["readme_status"] = "NOT_FOUND_OR_UNAVAILABLE"
        result["readme_url"] = None
        result["readme_sha256"] = None
        result["readme_size_bytes"] = None
        result["evidence_status"] = "CAPABILITY_DOCUMENTED_METADATA_ONLY"
        return result

    metadata_text = "\n".join([
        record.get("full_name") or "", record.get("description") or "",
        " ".join(normalise_topics(record.get("topics")))
    ])
    combined = metadata_text + "\n" + text
    overview = extract_readme_signal_text(text)
    signal_text = metadata_text + "\n" + overview
    classification = apply_repository_type(classify_text(combined, signal_text=signal_text), combined, record.get("full_name", ""))
    # Preserve existing categories if README provides fewer terms than metadata.
    all_categories = sorted(set(record.get("categories", [])) | set(classification["categories"]))
    all_labels = [CATEGORY_RULES[k]["label"] for k in all_categories if k in CATEGORY_RULES]
    merged_classification = dict(classification)
    merged_classification["categories"] = all_categories
    merged_classification["category_labels"] = all_labels
    merged_classification["category_match_terms"] = {
        **record.get("category_match_terms", {}),
        **classification.get("category_match_terms", {})
    }
    if classification.get("repository_type") in EXCLUDED_REFERENCE_TYPES:
        merged_classification["revenue_relevance_score"] = classification.get("revenue_relevance_score", 0)
        merged_classification["revenue_relevance"] = "REFERENCE_OR_RESOURCE_DIRECTORY"
        merged_classification["classification_confidence"] = "TYPE_FILTERED_REFERENCE_COLLECTION"
        merged_classification["business_model_candidates"] = []
    else:
        # Recompute from the current overview-scoped signal. Never preserve a legacy
        # maximum score produced by incidental terms deeper in the README.
        merged_classification["revenue_relevance_score"] = classification.get("revenue_relevance_score", 0)
        merged_classification["business_model_candidates"] = classification.get("business_model_candidates", [])
    merged_classification["revenue_signal_categories"] = classification.get("revenue_signal_categories", [])
    merged_classification["revenue_signal_terms"] = classification.get("revenue_signal_terms", [])
    merged_classification["revenue_capabilities"] = classification.get("revenue_capabilities", [])[:50]
    merged_classification["revenue_claims_detected"] = classification.get("revenue_claims_detected", [])
    for key, value in merged_classification.items():
        result[key] = value

    claim_terms = classification.get("revenue_claims_detected", [])
    # Only claims in the concise project overview are surfaced; table references and unrelated deep-document mentions are ignored.
    if result.get("repository_type") in EXCLUDED_REFERENCE_TYPES:
        result["evidence_status"] = "REFERENCE_CONTENT_ONLY"
    # Claims in a README remain self-reported and never count as independently verified revenue.
    elif claim_terms:
        result["evidence_status"] = "SELF_REPORTED_REVENUE_CLAIM"
    elif any(term in signal_text.lower() for term in ("payment", "checkout", "subscription", "affiliate", "commission", "orders", "billing")):
        result["evidence_status"] = "CAPABILITY_DOCUMENTED"
    else:
        result["evidence_status"] = "CAPABILITY_SIGNAL_IN_README"
    result["actual_revenue_verified"] = False
    result["readme_status"] = "FETCHED_AND_ANALYZED"
    result["readme_url"] = url
    result["readme_sha256"] = digest
    result["readme_size_bytes"] = size_bytes
    result["classification_version"] = CLASSIFICATION_VERSION
    result["evidence_excerpts"] = evidence_excerpts(overview, result.get("revenue_capabilities", []))
    result["verification_gaps"] = [
        "README is project-authored documentation, not independent proof of earnings.",
        "Source code has not been fully audited or executed.",
        "Real customer payment settlements and bank receipts have not been verified.",
        "Net profit after refunds, taxes, payment fees, advertising, hosting and labour has not been verified.",
        "Deployment security, external service costs, API terms, platform policies and license fit require review."
    ]
    return result


def build_outputs(records: dict[str, dict[str, Any]], stats: dict[str, Any]) -> None:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    rows = sorted(records.values(), key=lambda r: (-int(r.get("revenue_relevance_score") or 0), -int(r.get("stars") or 0), r.get("full_name", "").lower()))

    storage_manifest = write_catalogue(
        rows,
        CATALOG_DIR,
        run_id=stats.get("scan_id") or NOW.strftime("%Y%m%dT%H%M%SZ"),
        classifier_version=CLASSIFICATION_VERSION,
        created_at=NOW_ISO,
        bucket_count=128,
        legacy_jsonl_path=JSONL_PATH,
    )


    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            flat = dict(row)
            for field in ("topics", "categories", "category_labels", "revenue_signal_categories", "revenue_signal_terms", "revenue_capabilities", "business_model_candidates", "revenue_claims_detected", "search_discovery_queries", "verification_gaps"):
                flat[field] = "; ".join(str(x) for x in (row.get(field) or []))
            flat["evidence_excerpts"] = " | ".join(compact(x.get("excerpt"), 250) for x in (row.get("evidence_excerpts") or []))
            writer.writerow(flat)

    by_category: dict[str, list[dict[str, Any]]] = {k: [] for k in CATEGORY_RULES}
    for row in rows:
        if not is_rankable_candidate(row):
            continue
        # Use overview-scoped revenue signals, not incidental deep-README tags.
        for category in row.get("revenue_signal_categories") or []:
            if category in by_category:
                by_category[category].append(row)

    lines = [
        "# Public GitHub Revenue Repository Catalog",
        "",
        f"> Auto-generated on {NOW_ISO}. Capability discovery only; this index is not proof of revenue or profitability.",
        "",
        f"**Catalog records:** {len(rows)}  |  **README-verified candidate shortlist:** {sum(1 for r in rows if is_rankable_candidate(r))}",
        "",
        "## Evidence legend",
        "",
        "- `CAPABILITY_DOCUMENTED`: README describes a revenue-related capability; actual sales unverified.",
        "- `SELF_REPORTED_REVENUE_CLAIM`: README contains a claim; independent confirmation is absent.",
        "- `actual_revenue_verified=false`: automated scanner never sets this to true.",
        "",
        "## Category directory",
        ""
    ]
    for category, rule in CATEGORY_RULES.items():
        cat_rows = by_category.get(category, [])
        lines.append(f"### {rule['label']} (`{category}`) — {len(cat_rows)} repositories")
        if not cat_rows:
            lines.append("\n_No matching repositories discovered yet._\n")
            continue
        lines.append("")
        for row in cat_rows[:int(CONFIG["category_index_max_repositories"])]:
            evidence = row.get("evidence_status", "")
            lines.append(
                f"- [{row.get('full_name')}]({row.get('url')}) — score **{row.get('revenue_relevance_score', 0)}**, "
                f"{row.get('classification_confidence', 'unknown')}, {evidence}; stars {row.get('stars', 0)}, "
                f"updated {str(row.get('pushed_at') or 'unknown')[:10]}"
            )
        if len(cat_rows) > int(CONFIG["category_index_max_repositories"]):
            lines.append(f"- _{len(cat_rows) - int(CONFIG['category_index_max_repositories'])} more in `repositories.csv` / `CATALOG_MANIFEST.json` plus deterministic shards._")
        lines.append("")
    INDEX_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    categories_count = {k: len(v) for k, v in by_category.items()}
    readme_hash_verified = sum(1 for r in rows if r.get("readme_status") == "FETCHED_AND_ANALYZED" and has_valid_readme_sha256(r))
    readme_research_reviewed = sum(1 for r in rows if r.get("readme_status") == "FETCHED_AND_ANALYZED")
    readme_unavailable = sum(1 for r in rows if r.get("readme_status") == "NOT_FOUND_OR_UNAVAILABLE")
    research_snapshot = None
    research_snapshot_path = REPORT_DIR / "research_snapshot_summary.json"
    if research_snapshot_path.exists():
        try:
            research_snapshot = json.loads(research_snapshot_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            research_snapshot = None

    summary = {
        "schema_version": "1.0",
        "classification_version": CLASSIFICATION_VERSION,
        "generated_at": NOW_ISO,
        "project": "GitHub Revenue Repository Intelligence",
        "scan_stats": stats,
        "catalog_total_records": len(rows),
        "revenue_relevant_records": sum(1 for r in rows if is_rankable_candidate(r)),
        "metadata_candidate_leads_pending_readme_verification": sum(1 for r in rows if is_metadata_candidate_eligible(r) and not is_rankable_candidate(r)),
        "current_classifier_readme_records": sum(1 for r in rows if r.get("readme_status") == "FETCHED_AND_ANALYZED" and has_valid_readme_sha256(r) and r.get("classification_version") == CLASSIFICATION_VERSION),
        "excluded_reference_records": sum(1 for r in rows if r.get("repository_type") in EXCLUDED_REFERENCE_TYPES or r.get("revenue_relevance") == "REFERENCE_OR_RESOURCE_DIRECTORY"),
        "unclassified_repository_type_records": sum(1 for r in rows if is_unclassified_repository_type(r)),
        "unclassified_above_threshold_records": sum(1 for r in rows if is_unclassified_repository_type(r) and int(r.get("revenue_relevance_score") or 0) >= int(CONFIG["minimum_revenue_relevance_score"])),
        "superseded_name_reuse_records": sum(1 for r in rows if r.get("repository_lifecycle_state") == "SUPERSEDED_NAME_REUSE"),
        "readme_analyzed_records": readme_hash_verified,
        "readme_hash_verified_records": readme_hash_verified,
        "readme_research_reviewed_records": readme_research_reviewed,
        "readme_unavailable_records": readme_unavailable,
        "readme_backlog_records": sum(1 for r in rows if needs_readme_hash_analysis(r)),
        "repository_type_review_backlog_records": sum(1 for r in rows if r.get("readme_status") == "FETCHED_AND_ANALYZED" and has_valid_readme_sha256(r) and is_unclassified_repository_type(r)),
        "classification_refresh_backlog_records": sum(1 for r in rows if needs_readme_classification_refresh(r)),
        "readme_analysis_queue_records": sum(1 for r in rows if needs_readme_analysis(r)),
        "actual_revenue_verified_records": sum(1 for r in rows if r.get("actual_revenue_verified") is True),
        "net_profit_verified_records": sum(1 for r in rows if r.get("net_profit_verified") is True),
        "evidence_status_counts": _count_by(rows, "evidence_status"),
        "relevance_counts": _count_by(rows, "revenue_relevance"),
        "repository_type_counts": _count_by(rows, "repository_type"),
        "category_counts": categories_count,
        "catalogue_storage": {
            "layout": "deterministic-sharded-jsonl",
            "partition_algorithm": storage_manifest["partition_algorithm"],
            "generation_dir": storage_manifest["generation_dir"],
            "bucket_count": storage_manifest["bucket_count"],
            "shard_count": storage_manifest["shard_count"],
            "total_records": storage_manifest["total_records"],
            "unique_repository_id_count": storage_manifest["unique_repository_id_count"],
            "fallback_identity_count": storage_manifest["fallback_identity_count"],
            "aggregate_shards_sha256": storage_manifest["aggregate_shards_sha256"],
            "compressed_export": storage_manifest["compressed_export"],
        },
        "top_candidates": [
            {"full_name": r.get("full_name"), "url": r.get("url"), "score": r.get("revenue_relevance_score"), "categories": r.get("revenue_signal_categories"), "evidence_status": r.get("evidence_status"), "actual_revenue_verified": r.get("actual_revenue_verified")}
            for r in rows if is_rankable_candidate(r)
        ][:50],
        "limitations": [
            "GitHub Search is query-driven and capped; this is not an exhaustive scan of every public repository.",
            "Repository-authored README content is not independent proof of revenue.",
            "Only current-version README records with a full raw-byte SHA-256 enter the candidate shortlist; metadata-only leads remain in a separate verification queue.",
            "Relevance scores and top-candidate order are keyword-based triage signals, not commercial-viability or revenue verification.",
            "Sponsor badges alone are not substantive open-source funding evidence.",
            "No repository source code is executed or fully audited by this scanner.",
            "actual_revenue_verified remains false until a human adds independent primary evidence."
        ]
    }
    if isinstance(research_snapshot, dict):
        summary["research_snapshot"] = research_snapshot
    (REPORT_DIR / "latest_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report_lines = [
        f"# Scan Report — {TODAY}", "", f"Generated: {NOW_ISO}", "",
        "## Run metrics", "",
        f"- Queries attempted: {stats.get('queries_attempted', 0)}",
        f"- Search results received (including duplicates): {stats.get('search_results_received', 0)}",
        f"- Unique repositories seen this run: {stats.get('unique_repositories_seen', 0)}",
        f"- README analyses this run: {stats.get('readmes_analyzed_this_run', 0)}",
        f"- README hash-verified in catalogue: {summary['readme_hash_verified_records']}",
        f"- Connector research README reviews: {summary['readme_research_reviewed_records']}",
        f"- Total catalog records: {len(rows)}",
        f"- README-verified candidate shortlist (current classifier only): {summary['revenue_relevant_records']}",
        f"- Metadata candidate leads held pending README verification: {summary['metadata_candidate_leads_pending_readme_verification']}",
        f"- READMEs classified with current version {CLASSIFICATION_VERSION}: {summary['current_classifier_readme_records']}",
        f"- Excluded reference/resource records: {summary['excluded_reference_records']}",
        f"- Unclassified repository types held for review: {summary['unclassified_repository_type_records']}",
        f"- Unclassified records above the score threshold, held out of shortlist: {summary['unclassified_above_threshold_records']}",
        f"- Older repository identities superseded by owner/name reuse: {summary['superseded_name_reuse_records']}",
        f"- README SHA-256 backlog: {summary['readme_backlog_records']}",
        f"- README files unavailable/not found: {summary['readme_unavailable_records']}",
        f"- README accounting: {summary['readme_hash_verified_records']} verified + {summary['readme_backlog_records']} pending + {summary['readme_unavailable_records']} unavailable = {summary['catalog_total_records']} catalogue records",
        f"- Hashed README records pending repository-type review: {summary['repository_type_review_backlog_records']}",
        f"- README records pending classification-version refresh: {summary['classification_refresh_backlog_records']}",
        f"- Combined README/type/classification analysis queue: {summary['readme_analysis_queue_records']}",
        f"- Independently verified actual revenue records: {summary['actual_revenue_verified_records']}",
        f"- Independently verified net-profit records: {summary['net_profit_verified_records']}",
        "", "## Category counts", ""
    ]
    for key, count in sorted(categories_count.items(), key=lambda x: (-x[1], x[0])):
        report_lines.append(f"- {CATEGORY_RULES[key]['label']}: {count}")
    report_lines += ["", "## Limitations", ""] + [f"- {x}" for x in summary["limitations"]]
    (REPORT_DIR / f"{TODAY}-summary.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    state = {
        "schema_version": "1.0",
        "project": "github-revenue-repository-intelligence",
        "last_scan_started_at": stats.get("scan_started_at"),
        "last_scan_completed_at": NOW_ISO,
        "last_scan_status": stats.get("status", "SUCCESS"),
        "last_scan_id": stats.get("scan_id"),
        "catalog_total_records": len(rows),
        "last_run_unique_candidates": stats.get("unique_repositories_seen", 0),
        "last_run_readmes_analyzed": stats.get("readmes_analyzed_this_run", 0),
        "readme_backlog_records": summary["readme_backlog_records"],
        "repository_type_review_backlog_records": summary["repository_type_review_backlog_records"],
        "classification_refresh_backlog_records": summary["classification_refresh_backlog_records"],
        "metadata_candidate_leads_pending_readme_verification": summary["metadata_candidate_leads_pending_readme_verification"],
        "current_classifier_readme_records": summary["current_classifier_readme_records"],
        "readme_analysis_queue_records": summary["readme_analysis_queue_records"],
        "readme_hash_verified_records": summary["readme_hash_verified_records"],
        "readme_unavailable_records": summary["readme_unavailable_records"],
        "actual_revenue_verified_records": summary["actual_revenue_verified_records"],
        "net_profit_verified_records": summary["net_profit_verified_records"],
        "next_action": (
            f"Prioritize {summary['repository_type_review_backlog_records']} hashed READMEs awaiting repository-type classification; {summary['readme_backlog_records']} README hashes remain pending and {summary['readme_unavailable_records']} files are unavailable."
            if summary["repository_type_review_backlog_records"] > 0 else
            f"Refresh {summary['classification_refresh_backlog_records']} hashed READMEs with the overview-scoped classifier; {summary['readme_backlog_records']} README hashes remain pending and {summary['readme_unavailable_records']} files are unavailable."
            if summary["classification_refresh_backlog_records"] > 0 else
            f"Continue raw-byte SHA-256 verification for {summary['readme_backlog_records']} unprocessed READMEs; {summary['readme_unavailable_records']} files are unavailable and {summary['unclassified_repository_type_records']} unknown-type repositories remain excluded from ranking."
            if summary["readme_backlog_records"] > 0 else
            f"Investigate metadata and alternate README paths for {summary['unclassified_repository_type_records']} unknown-type repositories; {summary['readme_unavailable_records']} files are unavailable and remain held out of ranking."
            if summary["unclassified_repository_type_records"] > 0 else
            "Begin evidence-first commercial diligence on the highest-ranked candidates: inspect source, license, deployment/security, buyer demand, payment settlement and net unit economics."
        ),
        "last_report": f"data/reports/{TODAY}-summary.md"
    }
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _count_by(rows: list[dict[str, Any]], field: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in rows:
        key = str(row.get(field) or "UNKNOWN")
        counts[key] = counts.get(key, 0) + 1
    return dict(sorted(counts.items()))


def main() -> int:
    parser = argparse.ArgumentParser(description="Discover public GitHub repositories with revenue-related capabilities.")
    parser.add_argument("--dry-run", action="store_true", help="Do not query GitHub; validate config/catalog outputs from current records.")
    parser.add_argument("--max-pages-per-query", type=int, default=int(CONFIG["default_pages_per_query"]))
    parser.add_argument("--readme-limit", type=int, default=int(CONFIG["default_readme_limit"]))
    parser.add_argument("--query-limit", type=int, default=0, help="Optional maximum number of query+sort combinations for testing.")
    args = parser.parse_args()

    if not (1 <= args.max_pages_per_query <= int(CONFIG["max_pages_per_query"])):
        parser.error(f"--max-pages-per-query must be 1..{CONFIG['max_pages_per_query']}")
    if not (0 <= args.readme_limit <= int(CONFIG["max_readme_limit"])):
        parser.error(f"--readme-limit must be 0..{CONFIG['max_readme_limit']}")

    scan_id = NOW.strftime("%Y%m%dT%H%M%SZ")
    stats: dict[str, Any] = {
        "scan_id": scan_id,
        "scan_started_at": NOW_ISO,
        "status": "SUCCESS",
        "queries_attempted": 0,
        "search_results_received": 0,
        "unique_repositories_seen": 0,
        "readmes_analyzed_this_run": 0,
        "search_errors": []
    }
    records = read_catalog()
    token = os.environ.get("GITHUB_TOKEN", "")

    if not args.dry_run:
        if not token:
            print("[WARN] GITHUB_TOKEN is empty. Public search will use unauthenticated quotas.", file=sys.stderr)
        query_jobs = []
        for query_obj in QUERY_CONFIG["queries"]:
            base_query = query_obj["query"]
            for sort in query_obj.get("metadata_sorts", ["updated", "stars"]):
                query_jobs.append((base_query, sort, query_obj.get("category"), "name_description_topics"))
            # GitHub repository search supports in:readme; this finds projects whose name is generic
            # but whose README documents a revenue-related capability.
            readme_query = query_obj.get("readme_query", base_query)
            for sort in query_obj.get("readme_sorts", ["updated"]):
                query_jobs.append((f"{readme_query} in:readme", sort, query_obj.get("category"), "readme"))
            # Include public forks as distinct discoverable repositories; parent relationships are recorded when available.
            for sort in query_obj.get("fork_sorts", ["updated"]):
                query_jobs.append((f"{readme_query} in:readme fork:true", sort, query_obj.get("category"), "readme_forks"))
        if args.query_limit:
            query_jobs = query_jobs[:args.query_limit]

        seen_this_run: dict[str, dict[str, Any]] = {}
        for index, (query, sort, _seed_category, scope) in enumerate(query_jobs, start=1):
            stats["queries_attempted"] += 1
            try:
                found, _total = search_repositories(
                    token, query, sort, args.max_pages_per_query,
                    float(CONFIG["search_request_interval_seconds"])
                )
                stats["search_results_received"] += len(found)
                for item in found:
                    if item.get("visibility") not in (None, "public") or item.get("private") is True:
                        continue
                    new_row = repository_record(item, query, sort, scope)
                    key = str(new_row.get("repository_id") or new_row["full_name"]).lower()
                    seen_this_run[key] = merge_record(seen_this_run.get(key, new_row), new_row) if key in seen_this_run else new_row
            except Exception as exc:  # keep other query families alive if one query fails
                stats["search_errors"].append({"query": query, "sort": sort, "scope": scope, "error": compact(exc, 500)})
                print(f"[ERROR] Search failed q={query!r} sort={sort} scope={scope}: {exc}", file=sys.stderr)
            finally:
                # Search endpoints have their own, much tighter request limit than core REST API.
                time.sleep(float(CONFIG["search_request_interval_seconds"]))

        stats["unique_repositories_seen"] = len(seen_this_run)
        for key, new_row in seen_this_run.items():
            records[key] = merge_record(records[key], new_row) if key in records else new_row

        reconcile_repository_name_reuse(records)

        # Work the oldest README-analysis backlog first so repeated scans do not starve smaller projects.
        backlog = []
        for key, row in records.items():
            if needs_readme_analysis(row):
                backlog.append((key, row))
        backlog.sort(key=lambda pair: readme_backlog_sort_key(pair[1]))
        selected = backlog[:args.readme_limit]
        print(f"[README] backlog={len(backlog)} selected={len(selected)} workers={CONFIG['readme_workers']}")
        if selected:
            with ThreadPoolExecutor(max_workers=int(CONFIG["readme_workers"])) as pool:
                future_map = {pool.submit(analyze_readme, row): key for key, row in selected}
                for future in as_completed(future_map):
                    key = future_map[future]
                    try:
                        records[key] = future.result()
                        stats["readmes_analyzed_this_run"] += 1
                    except Exception as exc:
                        records[key]["readme_status"] = "FETCH_ERROR"
                        records[key]["last_readme_error"] = compact(exc, 500)
                        print(f"[WARN] README analysis error for {records[key].get('full_name')}: {exc}", file=sys.stderr)

        if stats["search_errors"] and stats["queries_attempted"] == len(stats["search_errors"]):
            stats["status"] = "FAILED"
        elif stats["search_errors"]:
            stats["status"] = "PARTIAL_SUCCESS"
    else:
        stats["status"] = "DRY_RUN"
        print("[DRY RUN] GitHub network scan skipped; rebuilding catalog exports from existing records.")

    build_outputs(records, stats)
    print(json.dumps({
        "status": stats["status"],
        "scan_id": scan_id,
        "queries_attempted": stats["queries_attempted"],
        "search_results_received": stats["search_results_received"],
        "unique_repositories_seen": stats["unique_repositories_seen"],
        "readmes_analyzed_this_run": stats["readmes_analyzed_this_run"],
        "catalog_total_records": len(records),
        "outputs": [str(JSONL_PATH.relative_to(ROOT)), str(CSV_PATH.relative_to(ROOT)), str(INDEX_PATH.relative_to(ROOT)), str((REPORT_DIR / 'latest_summary.json').relative_to(ROOT)), str(STATE_PATH.relative_to(ROOT))]
    }, indent=2))
    return 1 if stats["status"] == "FAILED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
