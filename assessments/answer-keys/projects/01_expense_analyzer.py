"""Reference solution for Project 01 - Python CLI Expense Analyzer.

Try the project yourself first. This file exists so you can compare decisions, and it is
the program that produced the files in projects/01-python-expense-analyzer/expected/.

Usage:  python 01_expense_analyzer.py expenses.csv --out out/
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

CENT = Decimal("0.01")
COLUMNS = ["id", "date", "description", "category", "amount"]


@dataclass(frozen=True)
class Expense:
    id: str
    day: date
    description: str
    category: str
    amount: Decimal


def parse_amount(text: str) -> Decimal:
    value = Decimal(text.strip().replace(",", ""))
    if not value.is_finite():
        raise InvalidOperation
    return value


def parse_row(row: dict, seen: set[str]) -> Expense | str:
    """Return an Expense, or the reason why the row is invalid (first matching rule wins)."""
    cell = {key: (row.get(key) or "").strip() for key in COLUMNS}
    if not cell["id"]:
        return "missing id"
    if cell["id"] in seen:
        return "duplicate id"
    try:
        day = date.fromisoformat(cell["date"])
    except ValueError:
        return "invalid date"
    if not cell["amount"]:
        return "missing amount"
    try:
        amount = parse_amount(cell["amount"])
    except InvalidOperation:
        return "invalid amount"
    if amount <= 0:
        return "amount must be positive"
    return Expense(cell["id"], day, cell["description"], cell["category"].lower() or "uncategorised", amount)


def load(path: Path) -> tuple[list[Expense], list[dict]]:
    expenses, invalid, seen = [], [], set()
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"missing columns: {', '.join(missing)}")
        for row in reader:
            result = parse_row(row, seen)
            if isinstance(result, str):
                invalid.append({"line": reader.line_num, "id": (row["id"] or "").strip(), "reason": result})
            else:
                seen.add(result.id)
                expenses.append(result)
    return expenses, invalid


def money(value: Decimal) -> str:
    return str(value.quantize(CENT, ROUND_HALF_UP))


def summarise(expenses: list[Expense], invalid: list[dict]) -> dict:
    months, categories = defaultdict(Decimal), defaultdict(Decimal)
    for e in expenses:
        months[e.day.strftime("%Y-%m")] += e.amount
        categories[e.category] += e.amount
    total = sum((e.amount for e in expenses), Decimal(0))
    ranked = sorted(categories.items(), key=lambda item: (-item[1], item[0]))
    return {
        "valid_records": len(expenses),
        "invalid_records": len(invalid),
        "total": money(total),
        "average_transaction": money(total / len(expenses)) if expenses else "0.00",
        "highest_category": ranked[0][0] if ranked else None,
        "monthly_spending": {m: money(v) for m, v in sorted(months.items())},
        "category_breakdown": [
            {"category": c, "total": money(v), "share_percent": str((v / total * 100).quantize(Decimal("0.1"), ROUND_HALF_UP))}
            for c, v in ranked
        ],
    }


def render(summary: dict) -> str:
    lines = [
        "EXPENSE REPORT",
        f"Valid records:       {summary['valid_records']}",
        f"Invalid records:     {summary['invalid_records']}",
        f"Total:               {summary['total']}",
        f"Average transaction: {summary['average_transaction']}",
        f"Highest category:    {summary['highest_category'] or '-'}",
        "",
        "Monthly spending",
        *[f"  {month}  {value:>10}" for month, value in summary["monthly_spending"].items()],
        "",
        "Category breakdown",
        *[f"  {c['category']:<16}{c['total']:>10}  {c['share_percent']:>5}%" for c in summary["category_breakdown"]],
    ]
    return "\n".join(lines) + "\n"


def write_outputs(folder: Path, summary: dict, invalid: list[dict]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    (folder / "report.txt").write_text(render(summary), encoding="utf-8", newline="\n")
    with (folder / "invalid_records.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, ["line", "id", "reason"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(invalid)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyse a CSV file of expenses.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args(argv)
    try:
        expenses, invalid = load(args.csv_file)
    except FileNotFoundError:
        print(f"error: file not found: {args.csv_file}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    summary = summarise(expenses, invalid)
    write_outputs(args.out, summary, invalid)
    print(render(summary), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
