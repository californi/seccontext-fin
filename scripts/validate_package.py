#!/usr/bin/env python3
"""Validate prompt/response references in the SecContext-Fin package."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "prompt_registry.csv"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    errors: list[str] = []
    with REGISTRY.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for index, row in enumerate(reader, start=2):
            prompt_path = ROOT / row["prompt_file"]
            response_path = ROOT / row["response_file"]
            if not prompt_path.exists():
                errors.append(f"line {index}: missing prompt {prompt_path}")
            elif row.get("prompt_sha256") and sha256(prompt_path) != row["prompt_sha256"]:
                errors.append(f"line {index}: prompt hash mismatch for {prompt_path}")
            if not response_path.exists():
                errors.append(f"line {index}: missing response {response_path}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print("Validation passed: prompts, responses, and hashes are consistent.")


if __name__ == "__main__":
    main()
