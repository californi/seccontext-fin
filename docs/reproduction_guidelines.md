# Reproduction Guidelines

This document describes how to inspect and reproduce the SecContext-Fin pilot package.

## 1. Prepare FinSim

FinSim is an external open-source system. To obtain a local copy:

```bash
bash scripts/fetch_finsim.sh
```

The script clones the public FinSim repository into `external/finsim`. If you already have a local copy, record its path and commit/version in your replication notes.

## 2. Inspect the Vulnerability Input

The original workbook is stored at:

```text
data/raw/original_database_finsim.xlsx
```

The normalized CSV files are:

```text
data/processed/vulnerability_table.csv
data/processed/top10_vulnerabilities.csv
cards/security_context_cards.csv
```

The Top-10 is treated as an input artifact produced from a preliminary LLM-assisted analysis. It is not treated as a vulnerability oracle.

## 3. Review Prompting Conditions

The pilot includes nine executions:

- `C1`: blind generic repository-only prompts.
- `C2`: targeted generic prompts with Top-10 ID, title, and file.
- `C3`: context-grounded prompts with Security Context Cards.

Prompts are in `prompts/`, responses are in `responses/`, and associations are in `registry/prompt_registry.csv`.

## 4. Validate Package Consistency

Run:

```bash
python3 scripts/validate_package.py
```

The script checks whether referenced prompt and response files exist and whether prompt hashes match the registry values.

## 5. Suggested Replication Path

1. Fetch or point to a local FinSim copy.
2. Read `data/processed/top10_vulnerabilities.csv`.
3. Inspect `cards/security_context_cards.csv`.
4. Compare C1, C2, and C3 prompts.
5. Inspect the corresponding responses.
6. Use `registry/prompt_registry.csv` to map each prompt/response to spreadsheet tuples.
7. Re-run prompts with a chosen LLM, recording model, date, settings, and reviewer notes.

## 6. Reporting New Results

When adding new runs, create:

- a prompt file in `prompts/`;
- a response file in `responses/`;
- a new row in `registry/prompt_registry.csv`;
- a short note in `protocol/qualitative_observations.md`.

