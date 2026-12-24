#!/usr/bin/env python3
"""grade.py SHEET.csv

Counts the answers of one sheet. "tested" counts only with a test date and the name of a record.
Exit code 0: twelve of twelve are tested. Exit code 1: something is missing. Reads one file, connects to nothing.
"""
import csv
import datetime
import sys

GRADES = ("tested", "designed", "unknown")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if [r.get("n") for r in rows] != [str(i) for i in range(1, 13)]:
        raise ValueError("the sheet must hold the questions 1 to 12, once each and in order")
    return rows


def grade(row):
    """(the grade that counts, a remark or None)"""
    word = (row.get("grade") or "").strip().lower()
    if word not in GRADES:
        return "unknown", f"'{word}' is no grade: use tested, designed or unknown"
    if word != "tested":
        return word, None
    try:
        datetime.date.fromisoformat((row.get("test_date") or "").strip())
    except ValueError:
        return "designed", "says tested, but there is no test date (YYYY-MM-DD)"
    if not (row.get("record") or "").strip():
        return "designed", "says tested, but names no record"
    return "tested", None


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        rows = read(argv[0])
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"cannot read the sheet: {e}")
        return 1
    count = dict.fromkeys(GRADES, 0)
    for r in rows:
        g, remark = grade(r)
        count[g] += 1
        print(f"{r['n']:>2}  {g:<9} {r['question']}" + (f"\n    {remark}" if remark else ""))
    print("  ".join(f"{g}: {count[g]}" for g in GRADES))
    if count["tested"] == 12:
        print("12 of 12 tested. That means you looked, not that the program is safe.")
        return 0
    print(f"NOT READY: {12 - count['tested']} of 12 have not been tested.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
