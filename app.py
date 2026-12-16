from flask import Flask, render_template, request, send_from_directory
from pathlib import Path
from werkzeug.utils import secure_filename
import pandas as pd
import json

from scoring import calculate_score


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
OUTPUT_FOLDER = BASE_DIR / "outputs"

UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


# Check whether a business matches the selected geography.
def check_geography(city, state, target_mode, target_city, target_state):

    if target_mode == "none":
        return True

    if target_mode == "city_state":
        return (
            bool(city and state and target_city and target_state)
            and city.strip().lower() == target_city.strip().lower()
            and state.strip().lower() == target_state.strip().lower()
        )

    if target_mode == "state":
        return (
            bool(state and target_state)
            and state.strip().lower() == target_state.strip().lower()
        )

    return False


# Find the keyword responsible for the classification.
def find_matched_keyword(description, industry, product_service):

    config_file = BASE_DIR / "config" / "categories.json"

    with open(config_file, "r", encoding="utf-8") as file:
        categories = json.load(file)

    industry_key = industry.lower()

    if industry_key not in categories:
        return "Not found"

    category_key = product_service.lower()
    text = description.lower()

    matches = [
        keyword
        for keyword in categories[industry_key][category_key]
        if keyword.lower() in text
    ]

    return max(matches, key=len) if matches else "Not found"


# Read CSV or Excel files.
def read_dataset(file_path):

    extension = file_path.suffix.lower()

    if extension == ".csv":
        return pd.read_csv(file_path)

    if extension == ".xlsx":
        return pd.read_excel(file_path)

    raise ValueError("Only CSV and Excel files are supported.")


# Safely retrieve a value from a dataset row.
def get_value(row, column):

    if not column or column not in row.index:
        return ""

    value = row[column]

    if pd.isna(value):
        return ""

    return str(value).strip()


# Prepare the scoring result for one business.
def create_business_result(
    business_name,
    description,
    geography_match,
    contact_available
):

    business = {
        "business_name": business_name,
        "description": description,
        "geography_match": str(geography_match),
        "contact_available": str(contact_available)
    }

    result = calculate_score(business)

    result["matched_keyword"] = find_matched_keyword(
        description,
        result["industry"],
        result["product_service"]
    )

    return result


# Homepage.
@app.route("/")
def home():
    return render_template("index.html")


# Upload and inspect the dataset.
@app.route("/upload", methods=["POST"])
def upload_file():

    file = request.files.get("file")

    if not file or file.filename == "":
        return "Please select a file.", 400

    filename = secure_filename(file.filename)
    extension = Path(filename).suffix.lower()

    if extension not in [".csv", ".xlsx"]:
        return "Only CSV and Excel files are supported.", 400

    file_path = UPLOAD_FOLDER / filename
    file.save(file_path)

    try:
        df = read_dataset(file_path)

    except Exception as error:
        return f"Could not read the uploaded file: {error}", 400

    if df.empty:
        return "The uploaded file has no records.", 400

    columns = df.columns.tolist()
    sample = df.head(5).fillna("").to_dict(orient="records")

    return render_template(
        "inspect.html",
        columns=columns,
        sample=sample,
        filename=filename,
        target_mode=request.form.get("target_mode", "none"),
        target_city=request.form.get("target_city", ""),
        target_state=request.form.get("target_state", "")
    )


# Process all uploaded business records.
@app.route("/process-upload", methods=["POST"])
def process_upload():

    filename = secure_filename(request.form.get("filename", ""))
    file_path = UPLOAD_FOLDER / filename

    if not filename or not file_path.is_file():
        return "Uploaded file not found. Please upload it again.", 400

    try:
        df = read_dataset(file_path)

    except Exception as error:
        return f"Could not read the uploaded file: {error}", 400

    # Map dataset columns.
    mapping = {
        "business_name": request.form.get("business_name"),
        "description": request.form.get("description"),
        "city": request.form.get("city"),
        "state": request.form.get("state"),
        "email": request.form.get("email"),
        "phone": request.form.get("phone")
    }

    for field in ["business_name", "description"]:

        if mapping[field] not in df.columns:
            return f"Please select a valid {field} column.", 400

    for field in ["city", "state", "email", "phone"]:

        if mapping[field] and mapping[field] not in df.columns:
            return f"Invalid column selected for {field}.", 400

    target_mode = request.form.get("target_mode", "none")
    target_city = request.form.get("target_city", "")
    target_state = request.form.get("target_state", "")

    results = []

    # Score each business.
    for _, row in df.iterrows():

        business_name = get_value(row, mapping["business_name"])
        description = get_value(row, mapping["description"])

        if not business_name or not description:
            continue

        # Use existing geography values if available.
        if "geography_match" in df.columns:

            geography_match = get_value(row, "geography_match")

        else:

            geography_match = str(check_geography(
                get_value(row, mapping["city"]),
                get_value(row, mapping["state"]),
                target_mode,
                target_city,
                target_state
            ))

        # Use existing contact values if available.
        if "contact_available" in df.columns:

            contact_available = get_value(row, "contact_available")

        else:

            contact_available = str(bool(
                get_value(row, mapping["email"])
                or get_value(row, mapping["phone"])
            ))

        try:

            result = create_business_result(
                business_name,
                description,
                geography_match,
                contact_available
            )

        except ValueError as error:

            return f"Invalid data in {business_name}: {error}", 400

        if target_mode == "none" and "geography_match" not in df.columns:

            result["components"]["geography"]["reason"] = (
                "No geography filter applied"
            )

        results.append(result)

    if not results:
        return "No valid business records were found.", 400

    # Prepare detailed business output.
    output_rows = []

    for result in results:

        output_row = {
            "Business Name": result["business_name"],
            "Industry": result["industry"],
            "Product/Service": result["product_service"],
            "Matched Keyword": result["matched_keyword"],
            "Final Score": result["score"]
        }

        for component, details in result["components"].items():

            output_row[f"{component.title()} Match"] = details["matched"]
            output_row[f"{component.title()} Points"] = details["points"]
            output_row[f"{component.title()} Reason"] = details["reason"]

        output_rows.append(output_row)

    output_df = pd.DataFrame(output_rows)

    # Industry-wise Pandas GroupBy aggregation.
    summary = output_df.groupby("Industry")["Final Score"].agg(
        ["count", "mean", "max", "min"]
    ).reset_index()

    summary_records = summary.to_dict(orient="records")

    # Product and Service classification totals.
    category_summary = (
        output_df["Product/Service"]
        .value_counts()
        .to_dict()
    )

    # Overall score statistics.
    average_score = round(output_df["Final Score"].mean(), 2)
    highest_score = output_df["Final Score"].max()
    lowest_score = output_df["Final Score"].min()

    # Save the detailed output.
    output_filename = "scored_businesses.csv"
    output_path = OUTPUT_FOLDER / output_filename

    output_df.to_csv(output_path, index=False)

    # Display the final dashboard.
    return render_template(
        "batch_result.html",
        results=results,
        total=len(results),
        summary=summary_records,
        category_summary=category_summary,
        average_score=average_score,
        highest_score=highest_score,
        lowest_score=lowest_score,
        output_filename=output_filename
    )


# Download the scored business report.
@app.route("/download/<filename>")
def download_file(filename):

    if filename != "scored_businesses.csv":
        return "File not found.", 404

    return send_from_directory(
        OUTPUT_FOLDER,
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)
