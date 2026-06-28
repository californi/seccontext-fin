# Prompt Execution Protocol - SecContext-Fin

This protocol records the new separated formulation with three conditions and three
executions per condition.

## C1 - Blind Generic
Three blind-generic agents inspected only `work/finsim-master`. They were instructed
not to read `analysis_outputs`, spreadsheets, PDFs, Security Context Cards, Top 10
lists, target-file hints, or prior responses. Their outputs were mapped post-hoc to
the curated Top 10 for overlap analysis.

## C2 - Targeted Generic
Three targeted-generic agents received only Top 10 ID, vulnerability title, and
affected file(s). They were instructed not to use Security Context Cards, detailed
spreadsheet rows, OWASP mappings, severities, spreadsheet descriptions, impacts, or
recommendations. Each produced one response per target.

## C3 - Context Grounded
Three context-grounded agents received `analysis_outputs/security_context_cards.md`
as structured context and inspected the repository to confirm evidence. Each produced
one response per target, explicitly separating confirmed evidence from inferred
recommendations and not-confirmed assumptions.

## Archival Rule
Every prompt execution has a prompt file and a response file. `prompt_registry.csv`
links each prompt execution to each spreadsheet tuple, and distinguishes post-hoc
blind overlap from direct targeted/context associations.
