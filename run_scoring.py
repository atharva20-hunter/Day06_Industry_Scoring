
from scoring import classify_business, calculate_score, save_score


# Sample business description
description = "Property rental and leasing"

# Classify the business
classification = classify_business(description)

# Calculate the score
result = calculate_score(
    industry=classification["industry"],
    product_service=classification["product_service"],
    geography_match=True,
    contact_available=True
    )

# Save the result
save_score(result)

# Display the result
print("Business Classification:", classification)
print("Scoring Result:", result)
print("Result saved successfully!")
