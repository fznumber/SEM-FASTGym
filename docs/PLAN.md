# Execution plan — Challenge 3.25

## Goal

Build an uncertainty-aware AFAS controller that improves on the official PPO policy under tight budgets and generalises to unseen specimens.

## Gate 0 — reproduce the baseline

- [ ] Install the pinned upstream package.
- [ ] Download and checksum the 2.69 GB dataset.
- [ ] Run the official ONNX self-check.
- [ ] Reproduce the official policy and classical baselines on fold 0.
- [ ] Report exact success, macro success, mean steps and failure distance at budgets 5/10/15/25/50.
- [ ] Record results by volume and specimen.

**Decision:** continue only if the baseline and evaluation protocol are reproducible.

## Gate 1 — one focused improvement

Implement an image-only controller with:

1. PPO/ONNX policy proposal;
2. local physical refinement around the proposed state;
3. actuator safety rails and no privileged simulator state;
4. confidence-aware stopping.

Compare against the official policy using identical starts, transition laws and RNG streams.

## Gate 2 — generalisation

- [ ] Leave-one-specimen-out evaluation.
- [ ] Contrast and noise augmentations.
- [ ] Analyse wrong-stop versus truncation versus leaving the measured area.
- [ ] Report budget–success curves and worst-volume performance.

## Stretch

- [ ] Transfer the controller to the EDMORE GeminiSEM SmartSEM interface.
- [ ] Calibrate magnification/WD step scaling without using hidden state.

## Deliverables

- Open-source code and pinned dependency revisions.
- Reproducible benchmark tables and figures.
- Ablation for every added component.
- Two-minute demonstration video.
- Two-page technical report.
