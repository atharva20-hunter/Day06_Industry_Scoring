# Day 06 – Industry Classification and Scoring

## 1. Assignment Overview

Implemented a rule-based business industry classification and scoring system.

The system identifies:
- Industry
- Product or Service
- Geography match
- Contact availability
- Final score out of 100

It also saves scoring components, reasons and final scores in a JSON file.

## 2. Project Files

- `config/categories.json` – Stores industry keywords for rental, manufacturing, logistics, IT and education.
- `scoring.py` – Contains classification, weight validation, scoring and JSON saving functions.
- `run_scoring.py` – Executes the classification and scoring workflow.
- `tests/test_scoring.py` – Contains 10 labelled cases and validation tests.
- `output/scoring_results.json` – Stores generated scoring results.
- `evidence/day06/notes.md` – Documents assignment implementation and learning evidence.

## 3. Industry and Product/Service Classification

Implemented keyword-based classification for five industries:

1. Rental
2. Manufacturing
3. Logistics
4. IT
5. Education

Each industry contains Product and Service keyword categories.

The system checks business descriptions against these keywords and identifies the matching industry and type.

If no keyword matches, the result is classified as Unknown.

## 4. Scoring Components and Weights

The scoring system uses four binary components.

| Component | Weight |
|---|---:|
| Industry | 40 |
| Product/Service | 30 |
| Geography | 20 |
| Contact | 10 |
| **Total** | **100** |

Note: The 40/30 split between Industry and Product/Service is an implementation assumption approved during development.

Each component has a Boolean value:
- True – Component matched.
- False – Component did not match.

The final score is calculated by adding the weights of matched components.

## 5. Component Reasons and Score Saving

Implemented a `save_score()` function in `scoring.py`.

The function saves the following information in `output/scoring_results.json`:

- Industry
- Product/Service
- Final score
- Binary scoring components
- Reasons for each component
- Saved timestamp

Example:
- Industry: Matched
- Product: Matched
- Geography: Matched
- Contact: Matched
- Final Score: 100

The JSON output was generated and verified successfully.

## 6. Test Results

Executed the following command:

`py -m unittest discover -s tests -v`

Results:

- Total test methods: 3
- Labelled cases: 10
- Invalid weights test: Passed
- Unknown industry test: Passed
- Final test status: Passed

### Acceptance Checks

| Test condition | Expected score | Actual score |
|---|---:|---:|
| Full match | 100 | 100 |
| Missing contact | 90 | 90 |
| Missing contact and geography | 70 | 70 |
| Unknown with geography and contact | 30 | 30 |
| Unknown without geography | 10 | 10 |

Additional checks:
- Unknown industry receives no industry or product points.
- Invalid scoring weights are rejected.
- All 10 labelled cases passed.

## 7. Learning Evidence

### Reference 1: Pandas GroupBy

Reference: https://pandas.pydata.org/docs/user_guide/groupby.html

**Section studied:** GroupBy operations and aggregation.

**Concept learned:** GroupBy divides data into groups and allows calculations such as count, sum and average for each group.

**Where it applies:** This concept can be used to summarize business scores by industry. Pandas GroupBy is not directly implemented in the current scoring code.

### Reference 2: Scikit-learn Working with Text Data

Reference: https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html

**Section studied:** Tokenization and feature extraction concepts.

**Concept learned:** Tokenization breaks text into smaller units, while feature extraction converts text into a representation that can be processed.

**Where it applies:** The current implementation uses predefined keyword matching from `categories.json`. Scikit-learn feature extraction and model training are not implemented.

## 8. Dependencies

- Python standard library
- No external Python packages required.

## 9. Limitations

- Classification depends on predefined keywords.
- Unmatched descriptions are classified as Unknown.
- Keyword matching currently uses substring matching.
- If multiple keywords match, the longest matching keyword is preferred.
- Scoring weights are rule-based.
- The final score is not a conversion probability.
- No predictive model is trained.
- Results are saved in a local JSON file rather than a database.

## 10. Project Status

- [x] Industry keyword mapping implemented.
- [x] Product/Service classification implemented.
- [x] Unknown industry handling implemented.
- [x] Binary scoring components implemented.
- [x] Component reasons generated.
- [x] Final score calculated.
- [x] Scoring weight validation implemented.
- [x] Scoring results saved to JSON.
- [x] Saved output verified.
- [x] Ten labelled cases tested.
- [x] Invalid weights tested.
- [x] Scoring workflow demonstrated.

## 11. Submission Details

- Daily hours: To be filled.
- Blockers: To be filled.
- Next steps: Final review and Git commit.
- Git commit hash: To be filled after committing.