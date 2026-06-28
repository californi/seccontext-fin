# Repository Structure

The package separates target-system reference, vulnerability evidence, prompts, outputs, and review metadata.

```text
.
├── cards/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── external/
│   └── finsim/
├── paper/
│   └── latex/
├── prompts/
├── protocol/
├── registry/
├── responses/
└── scripts/
```

The `external/finsim` directory is intentionally empty until `scripts/fetch_finsim.sh` is executed.

