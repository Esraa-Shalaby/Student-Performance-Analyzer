import pandas as pd


def analyze_students(file_path):

    # Read student data
    df = pd.read_csv(file_path)

    # Calculate average
    df["average"] = df[
        ["math", "python", "operating_system"]
    ].mean(axis=1).round(2)

    # Determine student status
    df["status"] = df["average"].apply(
        lambda mark: "Pass" if mark >= 50 else "Fail"
    )

    # Get highest student
    top_student = df.loc[df["average"].idxmax()]

    # Calculate success rate
    success_rate = (
        (df["status"] == "Pass").sum() / len(df)
    ) * 100

    return df, top_student, success_rate