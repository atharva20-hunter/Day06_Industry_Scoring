
# Day 06 – Industry Classification and Scoring

## 1. Objective
Implemented a rule-based system to classify businesses by industry and Product/Service type, calculate scores out of 100, and generate an industry-wise report.

## 2. Implementation
- `config/categories.json` – Stores keywords for Rental, Manufacturing, Logistics, IT and Education.
- `scoring.py` – Handles classification, scoring, Boolean validation and scoring weights.
- `run_scoring.py` – Reads CSV records, calculates scores, saves JSON results and generates a Pandas report.
- `data/fixtures/businesses.csv` – Contains 10 sample business records.
- `data/scored_businesses.json` – Stores the generated scoring results.
- `tests/test_scoring.py` – Contains 10 labelled cases and additional validation tests.
- `requirements.txt` – Lists the Pandas dependency.

Unmatched business descriptions are classified as Unknown.

## 3. Scoring Weights

| Component | Weight |
|---|---:|
| Industry | 40 |
| Product/Service | 30 |
| Geography | 20 |
| Contact | 10 |
| **Total** | **100** |

The 40/30 split between Industry and Product/Service is an implementation assumption.

Each component records its match status, reason and points. The final score is the sum of matched component points. Invalid weights that do not total 100 are rejected.

## 4. Test Results

Command: `py -m unittest discover -s tests -v`

- 10 labelled cases: Passed
- Full match: 100
- Missing contact: 90
- Missing contact and geography: 70
- Unknown industry receives no industry or Product/Service points.
- Invalid weights: Rejected
- Invalid Boolean values: Rejected.

**Final test status: All 4 test methods passed.**

## 5. CSV Workflow and Pandas Report

Command: `py run_scoring.py`

- Reads 10 sample records using `csv.DictReader()`.
- Classifies each business and calculates its score.
- Displays component reasons and points.
- Saves results to `data/scored_businesses.json`.
- Uses Pandas GroupBy to calculate count, mean, maximum and minimum scores by industry.

The generated report includes Rental, Manufacturing, Logistics, IT, Education and Unknown.

## 6. Learning Evidence

**Pandas GroupBy**
- Topic: Grouping and aggregation.
- Concept: GroupBy separates records into groups and calculates summaries such as count, average, maximum and minimum.
- Application: Implemented in `run_scoring.py` using `df.groupby("industry")["score"].agg(...)`.

**Scikit-learn Text Analytics**
- Topic: Tokenization and feature extraction.
- Concept: Tokenization splits text into smaller units; feature extraction converts text into usable features.
- Application: Studied these concepts. The current implementation uses predefined keyword matching; scikit-learn feature extraction and model training are not implemented.

## 7. Dependencies and Limitations
- Python standard library modules: csv, json and pathlib.
- External dependency: Pandas.
- Classification depends on predefined keywords.
- Unmatched descriptions are classified as Unknown.
- Keyword matching currently uses substring matching.
- CSV data contains sample fixture records, not real customer data.
- Results are saved locally in JSON format.
- No predictive model is trained.
- The score is not a conversion probability.
- This is a separate runnable assignment repository; integration into another application has not been demonstrated.

## 8. Submission Details
- Daily hours: 8 hours (update to actual total before submission).
- Blockers: None reported.
- Next steps: Verify Git changes and push the final implementation.
- Git commit hash: Update after final commit.


## 9. For execution
1. execute run_scoring.py - py run_scoring.py
2. execuit test - py -m unittest discover -s tests -v