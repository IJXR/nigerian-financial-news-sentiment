"""Explainable keyword baseline for Nigerian financial headlines."""
import argparse
import csv
import re
import sys
from pathlib import Path

POSITIVE = {
    "gain": 1.0, "gains": 1.0, "rally": 1.2, "rallies": 1.2, "profit": 1.0,
    "profits": 1.0, "growth": .9, "surge": 1.1, "surges": 1.1, "dividend": .9,
    "upgrade": .8, "expansion": .7, "recovery": .8, "record": .5, "strong": .6,
    "exceeds": .7, "naira": 0.0, "investment": .3,
}
NEGATIVE = {
    "loss": -1.0, "losses": -1.0, "plunge": -1.2, "plunges": -1.2, "fraud": -1.2,
    "default": -1.1, "decline": -.8, "declines": -.8, "slump": -1.0, "slumps": -1.0,
    "layoff": -.8, "layoffs": -.8, "debt": -.5, "inflation": -.5, "devaluation": -1.0,
    "weak": -.6, "risk": -.4, "pressure": -.4, "pressures": -.4, "crisis": -1.0,
}
LEXICON = POSITIVE | NEGATIVE
NEGATORS = {"not", "no", "never", "without", "fails", "failed", "lack"}

def analyze(text: str):
    tokens = re.findall(r"[a-z]+", text.lower())
    score = 0.0
    matches = []
    for i, token in enumerate(tokens):
        value = LEXICON.get(token)
        if value is None:
            continue
        negated = any(t in NEGATORS for t in tokens[max(0, i - 3):i])
        adjusted = -value if negated else value
        score += adjusted
        matches.append({"term": token, "contribution": adjusted, "negated": negated})
    if score >= .2:
        label = "positive"
    elif score <= -.2:
        label = "negative"
    else:
        label = "neutral_or_uncertain"
    return {"label": label, "score": round(score, 3), "matched_terms": matches,
            "method": "small rule-based lexicon; unvalidated baseline"}

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "headline" not in reader.fieldnames:
            raise ValueError("CSV needs a 'headline' column")
        return [row["headline"] for row in reader if row.get("headline", "").strip()]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", nargs="*", help="headline to analyze")
    parser.add_argument("--csv", type=Path, help="CSV with a headline column")
    args = parser.parse_args()
    headlines = read_csv(args.csv) if args.csv else [" ".join(args.text)]
    if not headlines[0]:
        parser.error("provide a headline or --csv file")
    for headline in headlines:
        print(f"{headline}\n{analyze(headline)}\n")

if __name__ == "__main__":
    main()
