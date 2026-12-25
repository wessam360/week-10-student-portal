from utils.csv_handler import load_students_csv

df = load_students_csv()

print("\nStudent Records:\n")

print(df[[
    "student_id",
    "name",
    "roll_number",
    "percentage"
]])

