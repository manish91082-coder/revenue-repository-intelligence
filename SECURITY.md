# Security Policy

Report vulnerabilities privately through GitHub's repository security advisory feature once the public repository exists. Do not publish secrets or working exploit details in public issues.

## Security design

- The scanner fetches public GitHub metadata and README text only.
- Discovered repository code is never executed.
- Workflow permissions are least-privilege: `contents: write` only, required to commit catalog outputs.
- No PAT is stored in the repository. The hosted workflow uses the ephemeral `GITHUB_TOKEN` provided by Actions.
- No user passwords, exchange keys, payment credentials or customer personal data are collected.
- README and metadata are treated as untrusted data. No prompt execution, shell interpolation or dynamic import is performed from discovered content.
- HTTP requests use explicit GitHub/raw.githubusercontent.com hosts; arbitrary URLs found in READMEs are not fetched.
