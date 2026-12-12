import matplotlib.pyplot as plt

def subject_boxplot(df):

    columns = [
        "Math",
        "Python",
        "Statistics",
        "DBMS",
        "English",
        "Study_Hours_Per_Week"
    ]

    plt.figure(figsize=(12, 6))

    df[columns].boxplot()

    plt.title("Subject Marks and Study Hours Distribution")
    plt.xlabel("Columns")
    plt.ylabel("Values")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.show()
def extracurricular_chart(df):

    counts = df["Extracurricular"].fillna("Unknown").value_counts()

    plt.figure(figsize=(9, 5))

    counts.plot(kind="bar")

    plt.title("Extracurricular Activity Distribution")
    plt.xlabel("Activity")
    plt.ylabel("Number of Students")

    plt.xticks(rotation=0)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.show()
import matplotlib.pyplot as plt

def department_performance_chart(df):

    report = df.groupby("Department")["Average"].mean()

    plt.figure(figsize=(9, 5))

    plt.bar(report.index, report.values)

    plt.title("Average Student Performance by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Marks")

    plt.xticks(rotation=30)

    plt.tight_layout()
    plt.show()
def average_distribution_chart(df):

    plt.figure(figsize=(8, 5))

    plt.hist(df["Average"], bins=10, edgecolor="black")

    plt.title("Distribution of Student Average Marks")
    plt.xlabel("Average Marks")
    plt.ylabel("Number of Students")

    plt.tight_layout()
    plt.show()
def study_hours_scatter(df):

    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["Study_Hours_Per_Week"],
        df["Average"],
        alpha=0.6
    )

    plt.title("Study Hours vs Student Average")
    plt.xlabel("Study Hours Per Week")
    plt.ylabel("Average Marks")

    plt.tight_layout()
    plt.show()
def subject_marks_boxplot(df):

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    plt.figure(figsize=(9, 5))

    plt.boxplot(
        [df[subject] for subject in subjects],
        tick_labels=subjects
    )

    plt.title("Subject-wise Marks Distribution")
    plt.xlabel("Subjects")
    plt.ylabel("Marks")

    plt.tight_layout()
    plt.show()
def grade_distribution_chart(df):

    grade_counts = df["Grade"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Student Grade Distribution")

    plt.tight_layout()
    plt.show()
def exam_date_performance_chart(df):

    date_performance = (
        df.groupby("Exam_Date")["Average"]
        .mean()
        .sort_index()
    )

    plt.figure(figsize=(10, 5))

    plt.plot(
        date_performance.index,
        date_performance.values,
        marker="o"
    )

    plt.title("Exam Date vs Average Student Performance")
    plt.xlabel("Exam Date")
    plt.ylabel("Average Marks")

    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()
def create_eda_dashboard(df):

    import os

    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    # 1. Department Performance
    department_avg = df.groupby("Department")["Average"].mean()

    axes[0, 0].bar(department_avg.index, department_avg.values)
    axes[0, 0].set_title("Department Performance")
    axes[0, 0].set_ylabel("Average Marks")
    axes[0, 0].tick_params(axis="x", rotation=30)

    # 2. Average Marks Distribution
    axes[0, 1].hist(df["Average"], bins=10, edgecolor="black")
    axes[0, 1].set_title("Average Marks Distribution")
    axes[0, 1].set_xlabel("Average Marks")
    axes[0, 1].set_ylabel("Number of Students")

    # 3. Study Hours vs Average
    axes[0, 2].scatter(
        df["Study_Hours_Per_Week"],
        df["Average"],
        alpha=0.6
    )
    axes[0, 2].set_title("Study Hours vs Average")
    axes[0, 2].set_xlabel("Study Hours Per Week")
    axes[0, 2].set_ylabel("Average Marks")

    # 4. Subject-wise Box Plot
    axes[1, 0].boxplot(
        [df[subject] for subject in subjects],
        tick_labels=subjects
    )
    axes[1, 0].set_title("Subject-wise Marks Distribution")
    axes[1, 0].set_ylabel("Marks")

    # 5. Grade Distribution
    grade_counts = df["Grade"].value_counts()

    axes[1, 1].pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%"
    )
    axes[1, 1].set_title("Grade Distribution")

    # 6. Exam Date vs Average
    date_avg = df.groupby("Exam_Date")["Average"].mean().sort_index()

    axes[1, 2].plot(
        date_avg.index,
        date_avg.values,
        marker="o"
    )
    axes[1, 2].set_title("Exam Date vs Performance")
    axes[1, 2].set_xlabel("Exam Date")
    axes[1, 2].set_ylabel("Average Marks")
    axes[1, 2].tick_params(axis="x", rotation=45)

    fig.suptitle(
        "STUDENT PERFORMANCE ANALYSIS DASHBOARD",
        fontsize=16
    )

    plt.tight_layout()

    os.makedirs("output", exist_ok=True)

    plt.savefig(
        "output/student_performance_dashboard.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
def correlation_heatmap(df):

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

    plt.figure(figsize=(10, 7))

    image = plt.imshow(
        correlation,
        cmap="coolwarm",
        vmin=-1,
        vmax=1
    )

    plt.colorbar(image)

    plt.xticks(
        range(len(columns)),
        columns,
        rotation=45
    )

    plt.yticks(range(len(columns)), columns)

    for i in range(len(columns)):
        for j in range(len(columns)):
            plt.text(
                j, i,
                round(correlation.iloc[i, j], 2),
                ha="center",
                va="center"
            )

    plt.title("Student Performance Correlation Heatmap")
    plt.tight_layout()
    plt.show()