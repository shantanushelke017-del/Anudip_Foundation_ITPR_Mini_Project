# Student Performance Analyzer

📌 Synopsis

This system analyzes student marks and generates insights like average score,
highest marks, and grade classification.

🎯 Features

- Input multiple student records
- Calculate average and grade for each student
- Identify topper and highest marks
- Show grade distribution and overall average

💡 Concepts

- Lists and dictionaries
- Optional: NumPy for numeric convenience

Requirements

- Python 3.7+
- (Optional) NumPy — install via `pip install -r requirements.txt`

Usage

1. Open a terminal in the project folder.
2. Run:

```bash
python StudentPerformanceAnalyzer/student_analyzer.py
```

3. Use the interactive menu to add, view, search, update, delete students, or
   view insights.

Example

```text
$ python StudentPerformanceAnalyzer/student_analyzer.py
===== Student Performance Analyzer =====
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Insights
7. Exit
Enter your choice: 1
Enter student name: Alice
Enter marks separated by commas (e.g., 75,88,92): 88,92,79
Added Alice — Average: 86.33, Grade: B
```

Notes & Next Steps

- Data is stored in memory only. Add JSON/CSV persistence or SQLite for
  permanent storage.
- Add validation, subject names, bulk import from CSV, and unit tests as
  improvements.

Files

- Script: [StudentPerformanceAnalyzer/student_analyzer.py](StudentPerformanceAnalyzer/student_analyzer.py)
- Requirements: [StudentPerformanceAnalyzer/requirements.txt](StudentPerformanceAnalyzer/requirements.txt)
