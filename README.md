# Algorithmic Fairness Lab

Compare selection rates and simple demographic parity gaps on synthetic decisions.

## Why this project is interesting

It explores a practical problem using understandable, inspectable Python logic instead of a heavy dependency stack.

## Requirements

- Python 3.9+
- No third-party dependencies

## Quick start

```bash
python main.py sample.csv
```

## Run tests

```bash
python -m unittest discover -v
```

## Project files

- `main.py` — working CLI application and reusable functions
- `test_main.py` — automated unit tests
- `sample.csv` or `sample.json` — synthetic sample input

## Limitations

This is a transparent educational prototype using synthetic/demo inputs. It is not validated for real-world decisions, safety-critical uses, or professional security assessments.

## Ideas to extend

Add a web dashboard, richer validation, real anonymized datasets, and performance benchmarks.
