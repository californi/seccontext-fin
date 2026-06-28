#!/usr/bin/env python3
"""Prepare CSV artifacts from the FinSim vulnerability workbook."""

from __future__ import annotations

import csv
from pathlib import Path

import openpyxl


ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / "data" / "raw" / "original_database_finsim.xlsx"
OUT = ROOT / "data" / "processed"
CARDS = ROOT / "cards"


def clean_row(row):
    values = list(row)
    while values and values[-1] is None:
        values.pop()
    return values


def write_csv(path: Path, rows: list[list[object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerows(rows)


def sheet_rows(sheet):
    return [clean_row(row) for row in sheet.iter_rows(values_only=True) if any(cell is not None for cell in row)]


def main() -> None:
    workbook = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)

    all_rows = sheet_rows(workbook["Banco de Dados_FinSim"])
    header_index = next(i for i, row in enumerate(all_rows) if row and row[0] == "id")
    vulnerability_rows = all_rows[header_index:]
    write_csv(OUT / "vulnerability_table.csv", vulnerability_rows)

    top10_rows = sheet_rows(workbook["Top_10_Vunerabilidades"])
    write_csv(OUT / "top10_vulnerabilities.csv", top10_rows)

    header = ["finding_id", "rank", "title", "asset_or_file", "severity", "evidence_summary", "assumptions", "mitigation_idea", "validation_idea"]
    card_rows = [header]
    for row in top10_rows[1:]:
        if not row or row[0] is None:
            continue
        rank = int(row[0])
        card_rows.append(
            [
                f"TOP-{rank:02d}",
                rank,
                row[1],
                row[2],
                row[3],
                row[4],
                "Candidate finding derived from an LLM-assisted preliminary analysis; requires human review.",
                row[6] if len(row) > 6 else "",
                "Review source evidence, implement mitigation, and add regression/security checks.",
            ]
        )
    write_csv(CARDS / "security_context_cards.csv", card_rows)


if __name__ == "__main__":
    main()
