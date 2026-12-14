# Day 06 – Industry Classification and Scoring

## 1. Objective
Implemented a rule-based system to classify businesses by industry and Product/Service type, calculate a score out of 100, and save scoring results.

## 2. Implementation
- `config/categories.json` – Stores keywords for Rental, Manufacturing, Logistics, IT and Education.
- `scoring.py` – Handles classification, scoring, weight validation and saving results.
- `run_scoring.py` – Runs the complete scoring workflow.
- `tests/test_scoring.py` – Contains 10 labelled cases and additional validation tests.
- `output/scoring_results.json` – Stores scoring results.

Unmatched business descriptions are classified as `Unknown`.

## 3. Scoring Weights

| Component | Weight |
|---|---:|
| Industry | 40 |
| Product/Service | 30 |
| Geography | 20 |
| Contact | 10 |
| **Total** | **100** |

The 40/30 split is an implementation assumption. Invalid weights that do not total 100 are rejected.

Each component has a match status and an explanatory reason. The final score is the sum of the weights for matched components.

## 4. Test Results

Command: `py -m unittest discover -s tests -v`

- 10 labelled cases: Passed
- Full match: 100
- Without contact: 90
- Without contact and geography: 70
- Unknown industry receives no industry or Product/Service points.
- Invalid weights: Rejected
- JSON saving test: Passed

**Final test status: All tests passed.**

## 5. Live Demonstration

Sample description: `Property rental and leasing`

- With contact available: Score 100.
- After changing contact availability to False: Score 90.

The changed result and component reasons were saved in the JSON output file.

## 6. Learning Evidence

**Pandas GroupBy**
- Topic: Grouping and aggregation.
- Concept: GroupBy separates records into groups and supports calculations such as count, sum and average.
- Application: Can be used to summarize business scores by industry. Not directly implemented.

**Scikit-learn Text Analytics**
- Topic: Tokenization and feature extraction.
- Concept: Tokenization splits text into smaller units; feature extraction converts text into usable features.
- Application: The current project uses predefined keyword matching instead of machine-learning feature extraction or model training.

## 7. Dependencies and Limitations

- Uses Python standard-library modules; no external packages required.
- Classification depends on predefined keywords.
- Unmatched descriptions are classified as Unknown.
- Results are stored in a local JSON file.
- No predictive model is trained.
- The score is not a conversion probability.
- This is a separate runnable project and repository.

## 8. Submission Details

- Daily hours: **8 hours**
- Blockers: To be confirmed.
- Next steps: Final Git review, commit and push to GitHub.
- Git commit hash:a2e7425

## 9. For execution
1. execute run_scoring.py - py run_scoring.py
2. execuit test - py -m unittest discover -s tests -v