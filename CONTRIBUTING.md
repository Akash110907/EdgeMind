# Contributing to EdgeMind

## Branch workflow

- Keep `main` releasable.
- Create a focused branch from the latest intended base.
- Use descriptive commits and open a pull request for review.
- Do not merge a change that has failing checks or unresolved hardware assumptions.

## Local Python checks

```powershell
python -m pip install -r software/chatbot/requirements.txt
python -m unittest discover -s tests -v
```

## Engineering rules

- Distinguish implemented, planned, mocked and hardware-verified behavior.
- Never commit `secrets.h`, passwords, tokens, private recordings or generated model files without explicit review.
- Record dataset provenance and license before using audio data.
- Keep model preprocessing consistent between training and embedded inference.
- Report per-class evaluation metrics; overall accuracy alone is insufficient for imbalanced datasets.
- Keep hardware tests reproducible: board revision, firmware version, wiring, power source, dataset/sample IDs and measured results.
