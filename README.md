# SecContext-Fin Replication Package

This repository supports the paper **"SecContext-Fin: Structuring LLM-Based Red/Blue Security Tools for the Secure Software Development Lifecycle"**.

SecContext-Fin organizes preliminary vulnerability findings from FinSim into Security Context Cards, structured red/blue prompts, LLM responses, and an audit registry. The package is intended for open science, replication, and future tool-building work.

## Repository URL

Public repository URL:

```text
https://github.com/californi/seccontext-fin
```

Replace `OWNER` with the GitHub user or organization that will host the repository. The same URL placeholder is marked in the paper with `\bento{}`.

## Contents

```text
data/raw/                         Original workbook used in the study
data/processed/                   Normalized CSV versions of the vulnerability table and Top-10 input
cards/                            Security Context Cards derived from the Top-10 input
prompts/                          Nine prompts: C1, C2, and C3 with three runs each
responses/                        Nine LLM responses associated with the prompts
registry/                         Prompt-response registry, execution manifest, overlap and evaluation tables
protocol/                         Prompting protocol and qualitative notes
scripts/                          Dataset preparation, package validation, and FinSim fetch helper
paper/latex/                      LaTeX source used for the paper version associated with this package
docs/                             Reproduction, data, AI use, and repository documentation
```

## Study Summary

The study uses FinSim as the target financial software system. An LLM-assisted preliminary vulnerability analysis produced a spreadsheet with candidate findings. The prioritized Top-10 subset was used as the empirical input for SecContext-Fin.

The pilot compares three prompting conditions:

- **C1 - Blind generic:** repository-only prompts, no Top-10 or card context.
- **C2 - Targeted generic:** Top-10 identifier, vulnerability title, and affected file.
- **C3 - Context grounded:** Security Context Cards with evidence, assumptions, mitigation, and validation fields.

## Quick Start

1. Clone or download this repository.
2. Optionally fetch FinSim:

   ```bash
   bash scripts/fetch_finsim.sh
   ```

3. Regenerate CSV artifacts from the workbook:

   ```bash
   python3 scripts/prepare_dataset.py
   ```

4. Validate that prompts, responses, and registry paths are consistent:

   ```bash
   python3 scripts/validate_package.py
   ```

5. Read `docs/reproduction_guidelines.md` for the intended replication workflow.

## Important Notes

- The vulnerability table is a preliminary LLM-assisted analysis, not an oracle.
- The Top-10 ordering follows the spreadsheet priority ordering.
- FinSim itself is an external open-source system. This package provides a fetch helper rather than redistributing or modifying the FinSim repository.
- LLM outputs are candidate analysis artifacts and require human review before being used as security decisions.

## AI Use Statement

AI tools were used for grammar revision and to support manual activities such as prompt drafting, organizing tables, comparing pilot outputs, and preparing documentation. The authors reviewed the security interpretations, paper claims, and replication materials.

