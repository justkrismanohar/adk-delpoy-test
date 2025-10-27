"""
Tool for getting the academic record of student. The Student report cotains and analysis of the courses passed and out standing credits.
"""
import os

# The agent will use this tool when it needs student performance data.
def get_student_report(student_id: str) -> str:
    """
    Loads and returns the academic performance report for a given student ID.
    The student ID must be a valid number of at most 9-digits.
    """

    file_path = os.path.join(os.path.dirname(__file__), "reports",f"{student_id}.txt")

    print(f"looking for file {file_path}")
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return f.read()
    else:
        return f"Error: No report found for student ID {student_id}."
