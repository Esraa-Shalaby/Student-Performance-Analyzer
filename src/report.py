def generate_report(df, top_student, success_rate):

    report = []

    report.append("STUDENT PERFORMANCE REPORT")
    report.append("=" * 40)

    report.append(f"Total Students: {len(df)}")

    report.append(
        f"Passed Students: {(df['status'] == 'Pass').sum()}"
    )

    report.append(
        f"Failed Students: {(df['status'] == 'Fail').sum()}"
    )

    report.append(
        f"Success Rate: {success_rate:.2f}%"
    )

    report.append(
        f"Top Student: {top_student['name']}"
    )

    report.append(
        f"Top Average: {top_student['average']}"
    )

    report.append("\nSTUDENT DETAILS")
    report.append("-" * 40)

    for _, student in df.iterrows():

        report.append(
            f"{student['name']} | "
            f"Average: {student['average']} | "
            f"Status: {student['status']}"
        )

    with open("output/report.txt", "w") as file:
        file.write("\n".join(report))

    print("\n".join(report))