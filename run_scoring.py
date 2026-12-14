
import csv
import json
import pandas as pd
from pathlib import Path

from scoring import calculate_score


# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Input and output files
CSV_FILE = BASE_DIR / "data" / "fixtures" / "businesses.csv"
OUTPUT_FILE = BASE_DIR / "data" / "scored_businesses.json"


def load_businesses():
    """Read business records from CSV."""

    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def main():

    businesses = load_businesses()
    results = []

    print("\n========== BUSINESS SCORING RESULTS ==========\n")

    for business in businesses:

        result = calculate_score(business)
        results.append(result)

        print("Business:", result["business_name"])
        print("Industry:", result["industry"])
        print("Product/Service:", result["product_service"])
        print("Score:", result["score"], "/ 100")

        print("Component Reasons:")

        for component, details in result["components"].items():
            print(
                component,
                "=>",
                details["reason"],
                "| Points:",
                details["points"]
            )

        print("---------------------------------------------")

    # Save results in JSON
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    # Create industry-wise summary using Pandas
    df = pd.DataFrame(results)

    summary = df.groupby("industry")["score"].agg(
        ["count", "mean", "max", "min"]
    )

    print("\n========== INDUSTRY-WISE SUMMARY ==========")
    print(summary)

    print("\nResults saved successfully!")
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
