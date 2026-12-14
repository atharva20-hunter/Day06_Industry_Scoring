import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

DEFAULT_WEIGHTS = {
    "industry": 40,
    "product": 30,
    "geography": 20,
    "contact": 10
}

def load_categories():
    config_file = BASE_DIR / "config" / "categories.json"

    with open(config_file, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_weights(weights):
    required = {"industry", "product", "geography", "contact"}

    if set(weights.keys()) != required:
        raise ValueError("Invalid scoring components")

    if any(
        not isinstance(value, (int, float))
        or isinstance(value, bool)
        or value < 0
        for value in weights.values()
    ):
        raise ValueError("Weights must be non-negative numbers")

    if sum(weights.values()) != 100:
        raise ValueError("Scoring weights must total 100")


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

    _, industry, product_service = max(matches)

    return {
        "industry": "IT" if industry == "it" else industry.title(),
        "product_service": product_service.title()
    }


def parse_boolean(value):
    value = str(value).strip().lower()

    if value in ("true", "1", "yes"):
        return True

    if value in ("false", "0", "no"):
        return False

    raise ValueError(f"Invalid Boolean value: {value}")


def calculate_score(business, weights=None):
    if weights is None:
        weights = DEFAULT_WEIGHTS.copy()

    validate_weights(weights)

    classification = classify_business(business["description"])

    industry = classification["industry"]
    product_service = classification["product_service"]

    geography_match = parse_boolean(business["geography_match"])
    contact_available = parse_boolean(business["contact_available"])

    matches = {
        "industry": industry != "Unknown",
        "product": (
            industry != "Unknown"
            and product_service != "Unknown"
        ),
        "geography": geography_match,
        "contact": contact_available
    }

    reasons = {
        "industry": "Industry identified" if matches["industry"]
        else "Industry not identified",

        "product": "Product/Service identified" if matches["product"]
        else "Product/Service not identified",

        "geography": "Geography matched" if matches["geography"]
        else "Geography not matched",

        "contact": "Contact available" if matches["contact"]
        else "Contact not available"
    }

    components = {}
    score = 0

    for component, matched in matches.items():
        points = weights[component] if matched else 0
        score += points

        components[component] = {
            "matched": matched,
            "reason": reasons[component],
            "points": points
        }

    return {
        "business_name": business["business_name"],
        "industry": industry,
        "product_service": product_service,
        "score": score,
        "components": components
    }
