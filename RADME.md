

# Student Performance Analyzer

A Python-based Exploratory Data Analysis (EDA) project that analyzes student academic performance using Pandas, NumPy, and Matplotlib.

The project explores student marks, department-wise performance, study hours, attendance, grades, and examination results through data cleaning, statistical analysis, and visualizations.

## Project Objectives

- Load and analyze student performance datasets.
- Identify and handle missing values.
- Detect and remove duplicate records.
- Analyze outliers and invalid data.
- Calculate total marks, average marks, grades, and results.
- Compare academic performance across departments.
- Visualize findings using Matplotlib.
- Export cleaned data and statistical summaries.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- VS Code
- Git and GitHub

## Dataset Information

The original student dataset contains:

- **510 records**
- **16 columns**
- Student details, department, attendance, study hours, extracurricular activities, and five subject marks.

After removing 10 exact duplicate records, the cleaned dataset contains **500 student records**.

## Project Structure

```text
student_performance_analyzer/
│
├── data/
│   ├── student_performance.csv
│   └── department_info.csv
│
├── output/
│   ├── cleaned_students.csv
│   ├── summary.json
│   ├── project_insights.txt
│   └── student_performance_dashboard.png
│
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── analysis.py
│   └── charts.py
│
├── venv/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Data Analysis and Cleaning

The project performs the following operations:

1. Missing-value analysis.
2. Duplicate-record identification and removal.
3. Gender data normalization.
4. Invalid study-hour handling.
5. Numerical missing-value imputation using median values.
6. Department-wise parental education imputation.
7. Examination date conversion.
8. Total marks and average calculation.
9. Grade assignment.
10. Pass/fail result calculation.

## Visualizations

The project generates a dashboard containing six visualizations:

1. Department Performance – Bar Chart
2. Average Marks Distribution – Histogram
3. Study Hours vs Average Marks – Scatter Plot
4. Subject-wise Marks Distribution – Box Plot
5. Grade Distribution – Pie Chart
6. Exam Date vs Performance – Line Chart

## Key Findings

- 510 original records were reduced to 500 after duplicate removal.
- Extracurricular information was missing for 178 students (35.6%).
- Mechanical recorded the highest department average of 61.83.
- B was the most common grade, with 174 students.
- 387 students passed and 113 students failed under the project's pass criteria.

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/sureshbabu2006/student-performance-analyzer.git
```

### 2. Navigate to the project directory

```bash
cd student-performance-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

```bash
python main.py
```

Generated files will be saved in the `output/` directory.

## Project Outputs

| File | Description |
|---|---|
| `cleaned_students.csv` | Cleaned student dataset with calculated features |
| `summary.json` | Statistical summary of student performance |
| `project_insights.txt` | Important findings from EDA |
| `student_performance_dashboard.png` | Six-chart visualization dashboard |

## Author

**Suresh Babu E**

GitHub: [sureshbabu2006](https://github.com/sureshbabu2006)

## Project Status

**Completed** – Data cleaning, exploratory analysis, visualizations, and output generation.

