
import json
from pathlib import Path
from datetime import datetime


# Default scoring weights
# Industry/Product split is our documented assumption.
DEFAULT_WEIGHTS = {
    "industry": 40,
    "product": 30,
    "geography": 20,
    "contact": 10
}


# Load industry categories from JSON
def load_categories():
    config_path = Path(__file__).parent / "config" / "categories.json"

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


# Validate scoring weights
def validate_weights(weights):
    required_components = {
        "industry", "product", "geography", "contact"
    }

    if set(weights.keys()) != required_components:
        raise ValueError("Invalid scoring components")

    if any(
        not isinstance(weight, (int, float)) or isinstance(weight, bool)
        or weight < 0
        for weight in weights.values()
    ):
        raise ValueError("Weights must be non-negative numbers")

    if sum(weights.values()) != 100:
        raise ValueError("Scoring weights must total 100")


# Identify industry and product/service
def classify_business(description):
    categories = load_categories()
    text = description.lower()

    matches = []

    for industry, types in categories.items():
        for product_service, keywords in types.items():
            for keyword in keywords:
                if keyword.lower() in text:
                    matches.append(
                        (len(keyword), industry, product_service)
                    )

    if not matches:
        return {
            "industry": "Unknown",
            "product_service": "Unknown"
        }

    # Prefer the longest matching keyword
    _, industry, product_service = max(matches)

    return {
        "industry": "IT" if industry == "it" else industry.title(),
        "product_service": product_service.title()
    }


# Calculate final business score
def calculate_score(
    industry,
    product_service,
    geography_match,
    contact_available,
    weights=None
):
    if weights is None:
        weights = DEFAULT_WEIGHTS.copy()

    validate_weights(weights)

    industry_match = industry != "Unknown"
    product_match = (
        industry_match and product_service != "Unknown"
    )

    components = {
        "industry": industry_match,
        "product": product_match,
        "geography": geography_match,
        "contact": contact_available
    }

    reasons = {}
    score = 0

    for component, matched in components.items():
        if matched:
            score += weights[component]
            reasons[component] = "Matched"
        else:
            reasons[component] = "Not matched"

    return {
        "industry": industry,
        "product_service": product_service,
        "score": score,
        "components": components,
        "reasons": reasons
    }


# Save scoring result to a JSON file
def save_score(result):
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "scoring_results.json"

    if output_file.exists():
        with open(output_file, "r", encoding="utf-8") as file:
            results = json.load(file)
    else:
        results = []

    saved_result = result.copy()
    saved_result["saved_at"] = datetime.now().isoformat()

    results.append(saved_result)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)
