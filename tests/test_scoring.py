
import unittest

from scoring import calculate_score, validate_weights


TEST_CASES = [
    {
        "name": "Rental full match",
        "description": "Property rental and leasing",
        "industry": "Rental",
        "product_service": "Service",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "Manufacturing full match",
        "description": "Manufacturing industrial goods",
        "industry": "Manufacturing",
        "product_service": "Product",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "Logistics full match",
        "description": "Transport and delivery services",
        "industry": "Logistics",
        "product_service": "Service",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "IT product full match",
        "description": "Software product development",
        "industry": "IT",
        "product_service": "Product",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "IT service full match",
        "description": "IT consulting and technical support",
        "industry": "IT",
        "product_service": "Service",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "Education full match",
        "description": "School education and teaching",
        "industry": "Education",
        "product_service": "Service",
        "geography": "True",
        "contact": "True",
        "expected": 100
    },
    {
        "name": "Rental without contact",
        "description": "Property rental",
        "industry": "Rental",
        "product_service": "Service",
        "geography": "True",
        "contact": "False",
        "expected": 90
    },
    {
        "name": "Manufacturing without contact and geography",
        "description": "Manufacturing machinery",
        "industry": "Manufacturing",
        "product_service": "Product",
        "geography": "False",
        "contact": "False",
        "expected": 70
    },
    {
        "name": "Unknown with geography and contact",
        "description": "Organic farming",
        "industry": "Unknown",
        "product_service": "Unknown",
        "geography": "True",
        "contact": "True",
        "expected": 30
    },
    {
        "name": "Unknown without geography",
        "description": "Unrelated business activity",
        "industry": "Unknown",
        "product_service": "Unknown",
        "geography": "False",
        "contact": "True",
        "expected": 10
    }
]


class TestScoring(unittest.TestCase):

    def test_labelled_cases(self):
        for case in TEST_CASES:
            with self.subTest(case=case["name"]):

                business = {
                    "business_name": case["name"],
                    "description": case["description"],
                    "geography_match": case["geography"],
                    "contact_available": case["contact"]
                }

                result = calculate_score(business)

                self.assertEqual(result["industry"], case["industry"])
                self.assertEqual(
                    result["product_service"],
                    case["product_service"]
                )
                self.assertEqual(result["score"], case["expected"])

                print(
                    case["name"],
                    "| Expected:", case["expected"],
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
            validate_weights(invalid_weights)

    def test_unknown_has_no_industry_or_product_points(self):
        business = {
            "business_name": "Unknown Business",
            "description": "Organic farming",
            "geography_match": "True",
            "contact_available": "True"
        }

        result = calculate_score(business)

        self.assertEqual(result["components"]["industry"]["points"], 0)
        self.assertEqual(result["components"]["product"]["points"], 0)

    def test_invalid_boolean_value(self):
        business = {
            "business_name": "Test Business",
            "description": "Property rental",
            "geography_match": "Maybe",
            "contact_available": "True"
        }

        with self.assertRaises(ValueError):
            calculate_score(business)


if __name__ == "__main__":
    unittest.main()
