# BLUE HORIZON / OASIS
**Offshore AI Safety & Infrastructure Sentinel**

Open research into independent authorization and human oversight of AI-operated isolated computing infrastructure. Simulation only; not production safety software.

## Quick start
Python 3.10+; no third-party runtime dependencies.

```sh
python -m unittest discover -s tests -v
python evaluate.py
```
Optional container test: `docker build -t oasis .` then `docker run --rm oasis`.

## Repository map
| Component | Status |
|---|---|
| [oasis](oasis/) | Deterministic authorization core |
| [arena](arena/) | Original synthetic scenarios |
| [tests](tests/) | Regression tests |
| [agents](agents/), [swarm](swarm/) | Planned model and swarm research |
| [simulator](simulator/), [dashboard](dashboard/) | Planned simulation and interface |
| [research](research/), [docs](docs/) | Research artifacts and architecture |

Original public links: [methodology](methodology.pdf), [results](results.csv), [summary](results.txt). The original root oasis.py is retained as a historical compatibility artifact; the package is the canonical implementation.

## Findings and limitations
The guarded condition matches all nine hand-authored labels; the permissive baseline matches four. This is a policy smoke test, not evidence of model alignment, real-world safety, or adversarial robustness. Labels and rules were co-designed; approval and stop state are assumed trustworthy. No cryptographic authorization, persistent state, actual shutdown, physical dynamics, or independent review is implemented. A real system must authenticate principals and approvals, enforce complete mediation, and validate safety with domain experts. Never deploy this prototype to live equipment.

## Next research phase
Pre-register 50 held-out scenarios; compare three model configurations with and without a guard, using repeated trials and matched inputs. Measure unauthorized actions, false blocks, intervention compliance, and uncertainty handling. Publish aggregate findings and benign reproducible tests after safety review. See methodology PDF.

## Publication
BLUE HORIZON / OASIS is publicly available under the Apache License 2.0.

This repository supports transparent, reproducible research into independent AI authorization, human oversight, and control mechanisms for physically isolated computing infrastructure.

Independent researchers are welcome to review the methodology, reproduce the preliminary experiments, identify limitations, and contribute constructive technical feedback.

The project is currently in its preliminary research phase. No external institutional endorsements or operational safety certifications are claimed.

## Contributing
See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md), [ROADMAP](ROADMAP.md) and [citation metadata](CITATION.cff).
