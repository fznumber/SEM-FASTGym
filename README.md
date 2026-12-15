# SEM-FASTGym solution — ML for Microscopy Hackathon 3

Solution for **Challenge 3.25 — Fast and Robust Autofocus–Autostigmation Adjustment on SEM**.

The goal is a fast, robust and uncertainty-aware AFAS controller that:

- operates from images and public instrument readbacks only;
- corrects focus and X/Y stigmation under tight acquisition budgets;
- stops reliably at the optimum instead of stopping early;
- generalises across specimens, magnifications and session conditions;
- can be transferred safely to another SEM control interface.

## Upstream resources

- Official challenge code: <https://github.com/zzy-kevin/SEM-FASTGym>
- Official dataset: <https://doi.org/10.5281/zenodo.25042491>
  - 40 real focus/stigmation volumes;
  - 25,346 micrographs at 388 × 388;
  - 10 real specimens.
- Pinned upstream commit: `95d5048c8623050ba747a8a16940952c23c87350`

The upstream repository is not vendored into this repository. Its code is MIT-licensed and the dataset is CC BY 4.0; attribution is recorded in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Development setup

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev,offline]"
pytest
```

The 2.69 GB dataset is intentionally excluded from Git. Download it with the upstream helper:

```bash
python scripts/download_dataset.py
```

## Repository layout

```text
SEM-FASTGym/
├── configs/                 # benchmark and controller configurations
├── docs/                    # design notes, experiment protocol and results
├── scripts/                 # dataset and reproducibility helpers
├── src/tilcayos_afas/       # our controller and evaluation package
├── tests/                   # unit and contract tests
├── pyproject.toml
└── THIRD_PARTY_NOTICES.md
```

## Current status

- [x] Public repository and clean project scaffold.
- [ ] Reproduce the official ONNX policy and benchmark baselines.
- [ ] Add image-only policy proposal + physical local refinement.
- [ ] Add uncertainty-aware stopping.
- [ ] Evaluate leave-one-specimen-out and domain shifts.
- [ ] Prepare the two-page report and two-minute demonstration.

See [`docs/PLAN.md`](docs/PLAN.md) for the execution plan and go/no-go gates.
