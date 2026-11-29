import os

from analyzer import analyze_students
from report import generate_report


def main():

    os.makedirs("output", exist_ok=True)

    data_path = "data/students.csv"

    df, top_student, success_rate = analyze_students(data_path)

    generate_report(df, top_student, success_rate)


if __name__ == "__main__":
    main()