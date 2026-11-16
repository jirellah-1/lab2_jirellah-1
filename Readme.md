# ALU Transcript Generator

## Project Overview

The ALU Transcript Generator is a Python application that reads student grades from a CSV file and calculates their academic performance. It validates assignment scores and weights, calculates the final grade and GPA, determines pass or fail status, and identifies formative assignments eligible for resubmission.

The project also includes a Bash script that automatically archives the grades file, creates a fresh CSV file, and records each operation in a log.

## Project Files

- `grade-evaluator.py` – Reads and evaluates student grades.
- `grades.csv` – Contains assignment names, categories, scores, and weights.
- `organizer.sh` – Archives the grades file and creates a new one.
- `organizer.log` – Records archiving operations.
- `archive/` – Stores previously archived grades files.

## CSV File Format

The grades.csv file must contain these four columns:

| Column | Description |
|---|---|
| assignment | Name of the assignment |
| group | Formative or Summative |
| score | Score between 0 and 100 |
| weight | Assignment percentage weight |

The total weight must equal 100%, with 60% Formative and 40% Summative.

## Features

- Validates assignment scores between 0 and 100.
- Checks that total weights equal 100%, with 60% Formative and 40% Summative.
- Calculates the final grade and GPA using the required formula.
- Determines whether a student passes or fails based on both categories.
- Identifies failed Formative assignments with the highest weight, including ties.
- Archives grades using a timestamp and records each operation.

## Requirements

- Python 3
- Bash shell (such as Git Bash on Windows)

The Python application uses Python's standard library.

## How to Run

### 1. Evaluate Grades

Open a terminal in the project directory and run:

```bash
python grade-evaluator.py
```

When prompted, enter:

```text
grades.csv
```

### 2. Run the Organizer

Run the following command when you want to archive the current grades file:

```bash
./organizer.sh
```

**Note:** The organizer moves the existing `grades.csv` into the `archive/` directory and creates a new empty `grades.csv`.

## GPA Formula

GPA = (Total Grade / 100) * 5.0

## Author

African Leadership University – BSE Year 1, Trimester 2

Individual Coding Lab – Lab 2