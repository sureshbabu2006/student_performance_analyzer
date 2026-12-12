
import pandas as pd


def missing_value_report(df):
    """
    Displays the number and percentage of missing values
    in each column.
    """
    missing = df.isnull().sum()
    missing_percentage = (missing / len(df)) * 100

    report = pd.DataFrame({
        "Missing Values": missing,
        "Missing Percentage": missing_percentage
    })

    print("\n========== MISSING VALUE REPORT ==========")
    print(report)


def duplicate_report(df):
    """
    Displays the number of duplicate records.
    """
    duplicate_count = df.duplicated().sum()

    print("\n     DUPLICATE REPORT        ")
    print("Total duplicate records:", duplicate_count)
def gender_report(df):
    print("\n        GENDER DISTRIBUTION         ")
    print(df["Gender"].value_counts(dropna=False))
def extracurricular_report(df):
    print("\n       EXTRACURRICULAR DISTRIBUTION          ")
    print(df["Extracurricular"].value_counts(dropna=False))
def subject_statistics(df):
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    print("\n       SUBJECT STATISTICS        ")
    print(df[subjects].describe())
def clean_gender(df):

    df["Gender"] = df["Gender"].str.strip().str.title()

    print("\n        CLEANED GENDER        ")
    print(df["Gender"].value_counts(dropna=False))

    return df
def outlier_report(df):
    columns = [
        "Math",
        "Python",
        "Statistics",
        "DBMS",
        "English",
        "Study_Hours_Per_Week"
    ]

    print("\n         OUTLIER DETAILS      ")

    for column in columns:
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - (1.5 * IQR)
        upper_limit = Q3 + (1.5 * IQR)

        outliers = df[
            (df[column] < lower_limit) |
            (df[column] > upper_limit)
        ]

        print(f"\n{column} Outliers:")
        print(outliers[["Student_ID", "Name", column]])
def check_invalid_study_hours(df):

    invalid = df[df["Study_Hours_Per_Week"] < 0]

    print("\n         INVALID STUDY HOURS         ")
    print(invalid[["Student_ID", "Name", "Study_Hours_Per_Week"]])
def check_duplicate_student_ids(df):

    duplicates = df[df.duplicated(
        subset=["Student_ID"],
        keep=False
    )]

    print("\n        DUPLICATE STUDENT IDs        ")
    print(duplicates[["Student_ID", "Name", "Department"]])
def verify_duplicate_records(df):

    duplicates = df[
        df.duplicated(subset=["Student_ID"], keep=False)
    ]

    print("\n          DUPLICATE RECORD VERIFICATION          ")

    for student_id, group in duplicates.groupby("Student_ID"):

        print(f"\nStudent ID: {student_id}")

        comparison = group.drop(columns=["Student_ID"])

        if comparison.nunique(dropna=False).max() == 1:
            print("Records are identical")
        else:
            print("Records are different")
            print(group.to_string(index=False))
def remove_duplicates(df):

    print("\n            DUPLICATE REMOVAL           ")

    before = len(df)

    cleaned_df = df.drop_duplicates()

    after = len(cleaned_df)

    print("Records before cleaning:", before)
    print("Records after cleaning:", after)
    print("Duplicates removed:", before - after)

    return cleaned_df
def handle_invalid_study_hours(df):

    invalid_count = (df["Study_Hours_Per_Week"] < 0).sum()

    df.loc[
        df["Study_Hours_Per_Week"] < 0,
        "Study_Hours_Per_Week"
    ] = float("nan")

    print("\n         INVALID VALUE HANDLING         ")
    print("Invalid values converted to missing:", invalid_count)

    return df
def cleaned_missing_report(df):

    missing = df.isnull().sum()
    percentage = (missing / len(df)) * 100

    report = pd.DataFrame({
        "Missing Values": missing,
        "Missing Percentage": percentage
    })

    print("\n      MISSING VALUES AFTER CLEANING        ")
    print(report[report["Missing Values"] > 0])
def categorical_missing_analysis(df):

    columns = [
        "Gender",
        "Parental_Education",
        "Extracurricular"
    ]

    print("\n       CATEGORICAL ANALYSIS      ")

    for column in columns:
        print(f"\n{column}")
        print(df[column].value_counts(dropna=False))
def numerical_missing_analysis(df):

    columns = [
        "Attendance_Pct",
        "Study_Hours_Per_Week",
        "Math",
        "Python",
        "English"
    ]

    print("\n        NUMERICAL MISSING ANALYSIS       ")

    print(df[columns].describe())
def fill_numerical_missing(df):

    columns = [
        "Attendance_Pct",
        "Study_Hours_Per_Week",
        "Math",
        "Python",
        "English"
    ]

    for column in columns:

        median_value = df[column].median()

        df[column] = df[column].fillna(median_value)

        print(f"{column} filled with median: {median_value}")

    return df
def verify_missing_values(df):

    print("\n          FINAL MISSING VALUE CHECK          ")

    print(df.isnull().sum())

    print("\nTotal missing values:", df.isnull().sum().sum())
def parental_education_by_department(df):

    print("\n          PARENTAL EDUCATION BY DEPARTMENT          ")

    print(
        df.groupby("Department")["Parental_Education"]
        .value_counts(dropna=False)
        .unstack(fill_value=0)
    )
def parental_education_modes(df):

    print("\n          DEPARTMENT-WISE MODES           ")

    for department, group in df.groupby("Department"):

        mode_value = group["Parental_Education"].mode()

        print(f"\n{department}:")
        print(mode_value.tolist())
def fill_parental_education(df):

    print("\n         PARENTAL EDUCATION IMPUTATION        ")

    for department in df["Department"].unique():

        mask = (
            (df["Department"] == department) &
            (df["Parental_Education"].isna())
        )

        mode_value = df.loc[
            df["Department"] == department,
            "Parental_Education"
        ].mode()[0]

        df.loc[mask, "Parental_Education"] = mode_value

        print(f"{department}: Filled with {mode_value}")

    return df
def inspect_missing_gender(df):

    missing_gender = df[df["Gender"].isna()]

    print("\n        MISSING GENDER RECORDS         ")

    print(
        missing_gender[
            ["Student_ID", "Name", "Department", "Section"]
        ].to_string(index=False)
    )
def extracurricular_by_department(df):

    print("\n        EXTRACURRICULAR BY DEPARTMENT        ")

    print(
        df.groupby("Department")["Extracurricular"]
        .value_counts(dropna=False)
        .unstack(fill_value=0)
    )
def convert_exam_date(df):

    df["Exam_Date"] = pd.to_datetime(
        df["Exam_Date"],
        format="%d-%m-%Y"
    )

    print("\n        DATE CONVERSION       ")
    print(df["Exam_Date"].head())

    return df
def calculate_total_average(df):

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    df["Total"] = df[subjects].sum(axis=1)

    df["Average"] = df["Total"] / len(subjects)

    print("\n       TOTAL AND AVERAGE        ")

    print(
        df[["Student_ID", "Name", "Total", "Average"]].head()
    )

    return df
def calculate_grade(df):

    def assign_grade(average):

        if average >= 90:
            return "O"
        elif average >= 80:
            return "A+"
        elif average >= 70:
            return "A"
        elif average >= 60:
            return "B+"
        elif average >= 50:
            return "B"
        elif average >= 40:
            return "C"
        else:
            return "F"

    df["Grade"] = df["Average"].apply(assign_grade)

    print("\n       GRADE DISTRIBUTION      ")
    print(df["Grade"].value_counts())

    return df
def calculate_result(df):

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    df["Result"] = df[subjects].ge(40).all(axis=1).map({
        True: "Pass",
        False: "Fail"
    })

    print("\n      PASS or FAIL DISTRIBUTION       ")
    print(df["Result"].value_counts())

    return df
def top_10_students(df):

    top_students = df.sort_values(
        by="Average",
        ascending=False
    ).head(10)

    print("\n     TOP 10 STUDENTS       ")

    print(
        top_students[
            ["Student_ID", "Name", "Department", "Total", "Average", "Grade", "Result"]
        ].to_string(index=False)
    )
def department_performance(df):

    report = df.groupby("Department").agg(
        Student_Count=("Student_ID", "count"),
        Average_Marks=("Average", "mean"),
        Highest_Marks=("Average", "max")
    ).round(2)

    print("\n        DEPARTMENT PERFORMANCE         ")
    print(report)
def export_cleaned_data(df):

    import os

    os.makedirs("output", exist_ok=True)

    df.to_csv(
        "output/cleaned_students.csv",
        index=False
    )

    print("\nCleaned dataset exported successfully")
import json
import os

def export_summary(df):

    summary = {
        "total_students": int(len(df)),
        "total_departments": int(df["Department"].nunique()),
        "overall_average": round(float(df["Average"].mean()), 2),
        "highest_average": round(float(df["Average"].max()), 2),
        "lowest_average": round(float(df["Average"].min()), 2),
        "grade_distribution": {
            str(k): int(v)
            for k, v in df["Grade"].value_counts().items()
        },
        "result_distribution": {
            str(k): int(v)
            for k, v in df["Result"].value_counts().items()
        },
        "department_average": {
            str(k): round(float(v), 2)
            for k, v in df.groupby("Department")["Average"].mean().items()
        }
    }

    os.makedirs("output", exist_ok=True)

    with open("output/summary.json", "w") as file:
        json.dump(summary, file, indent=4)

    print("Summary JSON exported successfully")
def correlation_analysis(df):

    columns = [
        "Attendance_Pct",
        "Study_Hours_Per_Week",
        "Math",
        "Python",
        "Statistics",
        "DBMS",
        "English"
    ]

    correlation = df[columns].corr()

    print("\n        CORRELATION MATRIX         ")
    print(correlation.round(2))

    return correlation
def attendance_performance_analysis(df):

    attendance_groups = pd.cut(
        df["Attendance_Pct"],
        bins=[0, 60, 70, 80, 90, 100],
        labels=[
            "Below 60%",
            "60–70%",
            "70–80%",
            "80–90%",
            "90–100%"
        ]
    )

    report = df.groupby(
        attendance_groups,
        observed=False
    )["Average"].agg(
        ["count", "mean", "max"]
    ).round(2)

    print("\n         ATTENDANCE PERFORMANCE         ")
    print(report)

    return report