# Qualitative Observations - New Formulation

The three-condition design reduces a key validity problem in the earlier setup. A
blind prompt is now used for discovery, while targeted generic and context-grounded
prompts are used for pairwise auditability comparison.

C1 showed that unconstrained repository analysis can surface important extra risks
that are absent from the curated Top 10. This is valuable, but it should not be
scored as if the agent had been asked to analyze the same spreadsheet tuple. Its
association with Top 10 records is therefore post-hoc.

C2 showed that once an agent receives the target title and file, it can usually
produce practical mitigations and validation ideas. However, it tends to summarize
evidence rather than preserve detailed lines, and it may phrase assumptions as facts.

C3 showed the best audit trail. The responses consistently named affected files,
retained line-level evidence, and marked TOP-09 as partially confirmed because the
local repository indicates Django 1.9.1 but does not prove runtime dependency status
or specific CVEs without additional evidence.
