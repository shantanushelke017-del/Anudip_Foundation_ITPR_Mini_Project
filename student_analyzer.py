"""
Student Performance Analyzer

Interactive command-line tool to record student marks and generate insights
such as average scores, topper, highest marks, and grade distribution.

Concepts: lists, dictionaries, optional NumPy usage for averages.
"""

from typing import List

try:
    import numpy as np
    _HAS_NUMPY = True
except Exception:
    _HAS_NUMPY = False


students = {}


def _parse_marks(s: str) -> List[float]:
    parts = [p.strip() for p in s.replace(';', ',').split(',') if p.strip()]
    marks = []
    for p in parts:
        try:
            marks.append(float(p))
        except ValueError:
            continue
    return marks


def _average(nums: List[float]) -> float:
    if not nums:
        return 0.0
    if _HAS_NUMPY:
        return float(np.mean(nums))
    return sum(nums) / len(nums)


def _grade(avg: float) -> str:
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    if avg >= 60:
        return "D"
    return "F"


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    marks_input = input("Enter marks separated by commas (e.g., 75,88,92): ")
    marks = _parse_marks(marks_input)
    if not marks:
        print("No valid marks entered. Student not added.")
        return
    avg = _average(marks)
    students[name] = {"marks": marks, "average": avg, "grade": _grade(avg)}
    print(f"Added {name} — Average: {avg:.2f}, Grade: {students[name]['grade']}")


def view_students():
    if not students:
        print("No student records found.")
        return
    print("\n--- Student Records ---")
    for name, info in students.items():
        marks = ", ".join((str(int(m)) if float(m).is_integer() else f"{m:.2f}") for m in info["marks"])
        print(f"\nName: {name}")
        print(f"Marks: {marks}")
        print(f"Average: {info['average']:.2f}")
        print(f"Grade: {info['grade']}")


def search_student():
    name = input("Enter student name to search: ").strip()
    info = students.get(name)
    if not info:
        print("Student not found.")
        return
    marks = ", ".join(str(m) for m in info["marks"])
    print(f"\n{name}: Marks: {marks} | Average: {info['average']:.2f} | Grade: {info['grade']}")


def update_student():
    name = input("Enter student name to update: ").strip()
    if name not in students:
        print("Student not found.")
        return
    print("Leave blank to keep existing marks.")
    marks_input = input("Enter new marks separated by commas: ").strip()
    if not marks_input:
        print("No changes made.")
        return
    marks = _parse_marks(marks_input)
    if not marks:
        print("No valid marks entered; nothing changed.")
        return
    avg = _average(marks)
    students[name] = {"marks": marks, "average": avg, "grade": _grade(avg)}
    print(f"Updated {name} — Average: {avg:.2f}, Grade: {students[name]['grade']}")


def delete_student():
    name = input("Enter student name to delete: ").strip()
    if name in students:
        del students[name]
        print("Student deleted.")
    else:
        print("Student not found.")


def insights():
    if not students:
        print("No data to analyze.")
        return
    averages = [info["average"] for info in students.values()]
    overall_avg = _average(averages)
    highest_mark = max(max(info["marks"]) for info in students.values())
    topper_name, topper_info = max(students.items(), key=lambda kv: kv[1]["average"])
    grade_dist = {}
    for info in students.values():
        grade_dist[info["grade"]] = grade_dist.get(info["grade"], 0) + 1

    print("\n--- Insights ---")
    print(f"Overall student average: {overall_avg:.2f}")
    print(f"Highest mark (any subject): {highest_mark:.2f}")
    print(f"Topper: {topper_name} ({topper_info['average']:.2f}, Grade {topper_info['grade']})")
    print("Grade distribution:")
    for g in sorted(grade_dist.keys()):
        print(f"  {g}: {grade_dist[g]}")


def _menu():
    print("\n===== Student Performance Analyzer =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Insights")
    print("7. Exit")


def main():
    while True:
        _menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            insights()
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
