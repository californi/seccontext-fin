# Data Dictionary

## `data/processed/vulnerability_table.csv`

Normalized export of the full vulnerability table from the workbook.

Important fields include:

- `id`: finding identifier in the spreadsheet.
- `repo_path`: repository segment or project path.
- `file_path`: file associated with the finding.
- `line_start`, `line_end`: source-code line range when available.
- `code_snippet`: evidence snippet.
- `vulnerability_category`: vulnerability family.
- `owasp_top10`: OWASP category recorded in the preliminary analysis.
- `likelihood_score`, `impact_score`, `severity_score`: spreadsheet scores.
- `severity_category`: textual severity label.
- `evidence_confidence`: confidence recorded in the preliminary analysis.
- `recommended_mitigation`: mitigation note.
- `status`: review/status note.

## `data/processed/top10_vulnerabilities.csv`

Prioritized Top-10 subset used as the main input in the paper.

Fields:

- `Rank`: priority order used in the study.
- `Vulnerability`: finding title.
- `File`: affected file(s).
- `Severity`: severity label.
- `Description`: summary of evidence.
- `Impact`: expected security impact.
- `Recommendation`: mitigation recommendation.

## `cards/security_context_cards.csv`

SecContext-Fin card representation derived from the Top-10 input.

Fields:

- `finding_id`: normalized Top-10 identifier, e.g., `TOP-01`.
- `rank`: Top-10 rank.
- `title`: finding title.
- `asset_or_file`: affected asset or source file.
- `severity`: severity label.
- `evidence_summary`: concise evidence statement.
- `assumptions`: explicit uncertainty and review note.
- `mitigation_idea`: candidate mitigation.
- `validation_idea`: candidate validation direction.

