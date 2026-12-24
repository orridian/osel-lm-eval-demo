# Is model B really better? Two lm-evaluation-harness runs

[![Demo](https://github.com/orridian/osel-lm-eval-demo/actions/workflows/demo.yml/badge.svg)](https://github.com/orridian/osel-lm-eval-demo/actions/workflows/demo.yml)

Compare two lm-evaluation-harness runs question by question. It uses [osel](https://github.com/orridian/osel), which runs on your computer: no account, no API key, no telemetry.

> The answers are **simulated**, in the file format of `--log_samples`. `make_data.py` made them; neither lm-evaluation-harness nor a model was run.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/orridian/osel-lm-eval-demo
cd osel-lm-eval-demo
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**1. Import both files.**

```bash
osel import lm-eval samples_sums_model_a.jsonl --metric exact_match -o a.json
osel import lm-eval samples_sums_model_b.jsonl --metric exact_match -o b.json
```

**2. Compare them.**

```bash
osel compare a.json b.json --paired-method auto
```

**3. Ask how small a gap these questions could show.**

```bash
osel power --from-runs a.json b.json
```

## Use your own results

Run `lm_eval` twice with `--log_samples` on the same task, and import the two `samples_*.jsonl` files.

Problems or questions: [osel issues](https://github.com/orridian/osel/issues).
Security problems: use GitHub's private vulnerability reporting on the osel repository.
