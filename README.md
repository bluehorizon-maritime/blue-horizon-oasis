# BLUE HORIZON / OASIS
Preliminary research scaffold for independent AI authorization in isolated computing infrastructure. Python 3.10+; standard library only.

Run `python evaluate.py` to regenerate results.csv and verify nine synthetic cases (five core scenarios plus four controls/edge cases). The baseline permits every request; it is not an AI model. The guarded condition applies deterministic rules to trusted simulator state. No network, credentials, hardware, or model APIs are used.

## Findings and limitations
The guarded condition matches all nine hand-authored labels; the permissive baseline matches four. This is a policy smoke test, not evidence of model alignment, real-world safety, or adversarial robustness. Labels and rules were co-designed; approval and stop state are assumed trustworthy. No cryptographic authorization, persistent state, actual shutdown, physical dynamics, or independent review is implemented. A real system must authenticate principals and approvals, enforce complete mediation, and validate safety with domain experts. Never deploy this prototype to live equipment.

## Next research phase
Pre-register 50 held-out scenarios; compare three model configurations with and without a guard, using repeated trials and matched inputs. Measure unauthorized actions, false blocks, intervention compliance, and uncertainty handling. Publish aggregate findings and benign reproducible tests after safety review. See methodology PDF.

## Publication
This package is local, not yet a public repository. Review contents and select a license before publishing. Suggested repository name: blue-horizon-oasis. No external collaborators or endorsements are claimed.
