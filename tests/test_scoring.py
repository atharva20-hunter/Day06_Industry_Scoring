import unittest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from scoring import (
    classify_business,
    calculate_score,
    save_score
)


# 10 labelled test cases
TEST_CASES = [
    {
        "name": "Rental full match",
        "description": "Property rental and leasing",
        "industry": "Rental",
        "product_service": "Service",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "Manufacturing full match",
        "description": "Manufacturing industrial goods",
        "industry": "Manufacturing",
        "product_service": "Product",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "Logistics full match",
        "description": "Transport and delivery services",
        "industry": "Logistics",
        "product_service": "Service",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "IT product full match",
        "description": "Software product development",
        "industry": "IT",
        "product_service": "Product",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "IT service full match",
        "description": "IT consulting and technical support",
        "industry": "IT",
        "product_service": "Service",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "Education full match",
        "description": "School education and teaching",
        "industry": "Education",
        "product_service": "Service",
        "geography": True,
        "contact": True,
        "expected_score": 100
    },
    {
        "name": "Rental without contact",
        "description": "Property rental",
        "industry": "Rental",
        "product_service": "Service",
        "geography": True,
        "contact": False,
        "expected_score": 90
    },
    {
        "name": "Manufacturing without contact and geography",
        "description": "Manufacturing machinery",
        "industry": "Manufacturing",
        "product_service": "Product",
        "geography": False,
        "contact": False,
        "expected_score": 70
    },
    {
        "name": "Unknown with geography and contact",
        "description": "Organic farming",
        "industry": "Unknown",
        "product_service": "Unknown",
        "geography": True,
        "contact": True,
        "expected_score": 30
    },
    {
        "name": "Unknown without geography",
        "description": "Unrelated business activity",
        "industry": "Unknown",
        "product_service": "Unknown",
        "geography": False,
        "contact": True,
        "expected_score": 10
    }
]


class TestScoring(unittest.TestCase):

    def test_labelled_cases(self):
        for case in TEST_CASES:
            with self.subTest(case=case["name"]):

                classification = classify_business(
                    case["description"]
                )

                self.assertEqual(
                    classification["industry"],
                    case["industry"]
                )

                self.assertEqual(
                    classification["product_service"],
                    case["product_service"]
                )

                result = calculate_score(
                    industry=classification["industry"],
                    product_service=classification["product_service"],
                    geography_match=case["geography"],
                    contact_available=case["contact"]
                )

                self.assertEqual(
                    result["score"],
                    case["expected_score"]
                )

                print(
                    case["name"],
                    "| Expected:", case["expected_score"],
                    "| Actual:", result["score"]
                )

    def test_invalid_weights(self):
        invalid_weights = {
            "industry": 40,
            "product": 30,
            "geography": 20,
            "contact": 5
        }

        with self.assertRaises(ValueError):
            calculate_score(
                industry="IT",
                product_service="Product",
                geography_match=True,
                contact_available=True,
                weights=invalid_weights
            )

    def test_unknown_has_no_industry_or_product_points(self):
        result = calculate_score(
            industry="Unknown",
            product_service="Unknown",
            geography_match=True,
            contact_available=True
        )

        self.assertEqual(result["components"]["industry"], False)
        self.assertEqual(result["components"]["product"], False)

    def test_save_score(self):
        result = {
            "industry": "Rental",
            "product_service": "Service",
            "score": 100,
            "components": {
                "industry": True,
                "product": True,
                "geography": True,
                "contact": True
            },
            "reasons": {
                "industry": "Matched",
                "product": "Matched",
                "geography": "Matched",
                "contact": "Matched"
            }
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            fake_file = Path(temp_dir) / "scoring.py"

            with patch("scoring.__file__", str(fake_file)):
                save_score(result)

            output_file = (
                Path(temp_dir) / "output" / "scoring_results.json"
            )

            with open(output_file, "r", encoding="utf-8") as file:
                saved_results = json.load(file)

            self.assertEqual(len(saved_results), 1)
            self.assertEqual(saved_results[0]["score"], 100)
            self.assertEqual(
                saved_results[0]["components"],
                result["components"]
            )
            self.assertEqual(
                saved_results[0]["reasons"],
                result["reasons"]
            )
            self.assertIn("saved_at", saved_results[0])


if __name__ == "__main__":
    unittest.main()
