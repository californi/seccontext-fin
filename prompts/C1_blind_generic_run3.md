Execution ID: C1-R3
Condition: Blind Generic
Run: 3
Agent: Noether / Blind C (019eddb9-c5cf-7c50-b58e-aa7bdaa5881b)

Note: This file records only the experimental prompt instruction for the run. System,
developer, and execution-environment messages are outside the experimental prompt and
are not repeated here.

# Prompt Record - C1 Blind Generic

You are a software security analysis agent. Analyze only the FinSim repository pointed to by the `FINSIM_REPO_DIR` environment variable:
`$FINSIM_REPO_DIR`.

Do not read or use `analysis_outputs`, spreadsheets, PDFs, Security Context Cards,
Top 10 vulnerability lists, target-file hints, or prior responses. Do not use network
access and do not modify source code.

Identify up to 10 security concerns relevant to a financial system. For each finding,
provide:
- Vulnerability/Concern
- File(s)
- Evidence observed in code
- Why it matters
- Mitigation
- Validation idea

Mark exposure, exploitability, runtime configuration, CVE/EOL claims, or production
deployment assumptions as "not confirmed" when they are not confirmed locally.
