
import csv
import sys
import os
import math


def load_csv_data():
    """
    Reads assignment information from a CSV file
    and converts scores and weights into numbers.
    """
    filename = input(
        "Enter the name of the CSV file to process (e.g., grades.csv): "
    ).strip()

    if not os.path.isfile(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            required_columns = ["assignment", "group", "score", "weight"]

            if not reader.fieldnames or not all(
                column in reader.fieldnames for column in required_columns
            ):
                raise ValueError(
                    "CSV must contain assignment, group, score, and weight columns."
                )

            for row_number, row in enumerate(reader, start=2):

                # Reject rows containing more values than the header allows.
                if row.get(None):
                    raise ValueError(
                        f"Row {row_number} contains unexpected extra columns."
                    )

                # Skip completely empty rows.
                if all(
                    value is None or not value.strip()
                    for value in row.values()
                ):
                    continue

                assignment = (row.get("assignment") or "").strip()
                group = (row.get("group") or "").strip()

                if not assignment or not group:
                    raise ValueError(
                        f"Assignment name or category is missing in row {row_number}."
                    )

                if not (row.get("score") or "").strip():
                    raise ValueError(
                        f"Score is missing in row {row_number}."
                    )

                if not (row.get("weight") or "").strip():
                    raise ValueError(
                        f"Weight is missing in row {row_number}."
                    )

                try:
                    score = float(row["score"])
                    weight = float(row["weight"])
                except (ValueError, TypeError):
                    raise ValueError(
                        f"Invalid score or weight for {assignment} in row {row_number}."
                    )

                assignments.append({
                    "assignment": assignment,
                    "group": group,
                    "score": score,
                    "weight": weight
                })

        return assignments

    except (OSError, csv.Error, ValueError) as error:
        print(f"Error reading CSV file: {error}")
        sys.exit(1)


def evaluate_grades(data):
    """
    Validates assignment scores and weights,
    calculates the final grade and GPA,
    determines pass/fail status,
    and identifies resubmission options.
    """

    print("\n--- Processing Grades ---")

    # Check whether the CSV contains assignments
    if not data:
        print("Error: No assignment data found.")
        return

    errors = []

    # STEP 1: Validate scores, weights, and categories
    for item in data:

        score = item["score"]
        weight = item["weight"]
        category = item["group"].lower()

        if not math.isfinite(score) or not 0 <= score <= 100:
            errors.append(
                f"Invalid score for {item['assignment']}: {score}. "
                "Scores must be between 0 and 100."
            )

        if not math.isfinite(weight) or weight < 0:
            errors.append(
                f"Invalid weight for {item['assignment']}: {weight}."
            )

        if category not in ["formative", "summative"]:
            errors.append(
                f"Invalid category for {item['assignment']}: "
                f"{item['group']}."
            )

    # Stop if there are invalid records
    if errors:
        print("\nValidation Errors:")
        for error in errors:
            print("-", error)
        return

    # STEP 2: Calculate assignment weights
    total_weight = sum(item["weight"] for item in data)

    formative_weight = sum(
        item["weight"] for item in data
        if item["group"].lower() == "formative"
    )

    summative_weight = sum(
        item["weight"] for item in data
        if item["group"].lower() == "summative"
    )

    # STEP 3: Validate all assignment weights
    if not math.isclose(total_weight, 100, abs_tol=0.001):
        errors.append("Total assignment weight must equal 100%.")

    if not math.isclose(formative_weight, 60, abs_tol=0.001):
        errors.append("Formative assignment weights must equal 60%.")

    if not math.isclose(summative_weight, 40, abs_tol=0.001):
        errors.append("Summative assignment weights must equal 40%.")

    if errors:
        print("\nWeight Validation Errors:")
        for error in errors:
            print("-", error)
        return

    # STEP 4: Calculate weighted grades
    formative_grade = sum(
        item["score"] * item["weight"] / 100
        for item in data
        if item["group"].lower() == "formative"
    )

    summative_grade = sum(
        item["score"] * item["weight"] / 100
        for item in data
        if item["group"].lower() == "summative"
    )

    total_grade = formative_grade + summative_grade

    # STEP 5: Calculate GPA
    gpa = (total_grade / 100) * 5.0

    # Calculate actual percentages within each category
    formative_percentage = (
        formative_grade / formative_weight
    ) * 100

    summative_percentage = (
        summative_grade / summative_weight
    ) * 100

    # STEP 6: Determine final academic status
    if formative_percentage >= 50 and summative_percentage >= 50:
        status = "PASSED"
    else:
        status = "FAILED"

    # STEP 7: Display academic results
    print("\n--- Academic Results ---")

    print(f"Formative Grade: {formative_percentage:.2f}%")
    print(f"Summative Grade: {summative_percentage:.2f}%")
    print(f"Total Grade: {total_grade:.2f}%")
    print(f"Final GPA: {gpa:.2f}/5.0")
    print(f"Final Status: {status}")

    # STEP 8: Find failed formative assignments
    failed_formative = [
        item for item in data
        if item["group"].lower() == "formative"
        and item["score"] < 50
    ]

    # STEP 9: Find the highest failed formative weight
    if failed_formative:

        highest_weight = max(
            item["weight"] for item in failed_formative
        )

        print("\n--- Resubmission Options ---")

        # Display every assignment tied at the highest weight
        for item in failed_formative:
            if math.isclose(
                item["weight"], highest_weight, abs_tol=0.001
            ):
                print(
                    f"- {item['assignment']} "
                    f"(Score: {item['score']}%, "
                    f"Weight: {item['weight']}%)"
                )

    else:
        print("\nNo formative assignments require resubmission.")


if __name__ == "__main__":

    # Load the CSV data
    course_data = load_csv_data()

    # Evaluate the grades
    evaluate_grades(course_data)
