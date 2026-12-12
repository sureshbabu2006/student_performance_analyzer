
import pandas as pd

def load_students():
    students = pd.read_csv("data/student_performance.csv")
    return students
