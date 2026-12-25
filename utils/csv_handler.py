import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "students.csv"


def load_students_csv():

    df = pd.read_csv(CSV_FILE)

    subjects = [
        "Mathematics",
        "English",
        "Physics",
        "Computer"
    ]

    required_columns = [
        "student_id",
        "name",
        "roll_number",
        "class",
        "Mathematics",
        "English",
        "Physics",
        "Computer"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    for subject in subjects:
        df[subject] = pd.to_numeric(
            df[subject],
            errors="coerce"
        )

    if df[subjects].isnull().any().any():
        raise ValueError(
            "Some subject marks are missing or invalid."
        )

    if ((df[subjects] < 0) | (df[subjects] > 100)).any().any():
        raise ValueError(
            "Marks must be between 0 and 100."
        )

    # Calculate total marks
    df["total_marks"] = df[subjects].sum(axis=1)

    df["percentage"] = (
        df["total_marks"] / 400
    ) * 100

    # Assign performance status
    def get_status(percentage):

        if percentage >= 80:
            return "Excellent"

        elif percentage >= 70:
            return "Good"

        elif percentage >= 50:
            return "Pass"

        else:
            return "Fail"

    df["status"] = df["percentage"].apply(get_status)

    return df
