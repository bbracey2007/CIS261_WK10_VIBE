#Bianca Bracey
# CIS261
# WK10 VIBE Coding

# Created with VIBE coding assistance.

FILE_NAME = "student_grades.txt"


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def create_student(name, student_id, test1, test2, test3):
    """Create a student record and calculate its average and grade."""
    average = (test1 + test2 + test3) / 3
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }


def prompt_user(prompt):
    """Read a response; return None when the user requests exit."""
    response = input(prompt).strip()
    if response == "\x1b":
        return None
    return response


def prompt_text(prompt, field_name):
    while True:
        value = prompt_user(prompt)
        if value is None:
            return None
        if not value:
            print(f"{field_name} cannot be blank.")
        elif "|" in value:
            print(f"{field_name} cannot contain the pipe character (|).")
        else:
            return value


def prompt_score(test_number):
    while True:
        value = prompt_user(f"Test {test_number} score (0-100): ")
        if value is None:
            return None
        try:
            score = float(value)
        except ValueError:
            print("Please enter a number from 0 to 100.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(students):
    name = prompt_text("Student name: ", "Name")
    if name is None:
        return
    student_id = prompt_text("Student ID: ", "Student ID")
    if student_id is None:
        return

    scores = []
    for test_number in range(1, 4):
        score = prompt_score(test_number)
        if score is None:
            return
        scores.append(score)

    students.append(create_student(name, student_id, *scores))
    print(f"Record added for {name}.")


def display_students(students):
    if not students:
        print("No student records to display.")
        return

    print(
        f"{'Name':<22} {'ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>5}"
    )
    print("-" * 81)
    for student in students:
        print(
            f"{student['name']:<22.22} {student['id']:<14.14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>5}"
        )


def display_statistics(students):
    if not students:
        print("No student records are available for class statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average:  {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average:   {class_average:.2f}")


def search_students(students):
    name = prompt_user("Enter the student name to search for: ")
    if name is None:
        return
    matches = [
        student for student in students
        if student["name"].casefold() == name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student found with the name {name!r}.")


def load_students(filename=FILE_NAME):
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping malformed record on line {line_number}.")
                    continue
                try:
                    scores = [float(fields[index]) for index in (2, 3, 4)]
                except ValueError:
                    print(f"Skipping invalid scores on line {line_number}.")
                    continue
                if not all(0 <= score <= 100 for score in scores):
                    print(f"Skipping out-of-range scores on line {line_number}.")
                    continue
                students.append(create_student(fields[0], fields[1], *scores))
    except FileNotFoundError:
        return students
    except OSError as error:
        print(f"Could not load {filename}: {error}")
    return students


def save_students(students, filename=FILE_NAME):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save {filename}: {error}")
        return False
    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def main():
    students = load_students()
    print(f"Loaded {len(students)} student record(s).")

    while True:
        print(
            "\nStudent Grade Calculator\n"
            "1. Add a student\n"
            "2. Display all students\n"
            "3. Display class statistics\n"
            "4. Search by name\n"
            "5. Save records\n"
            "Type ESC then Enter to exit."
        )
        choice = prompt_user("Choose an option: ")
        if choice is None or choice.casefold() in {"esc", "exit"}:
            break
        if choice == "1":
            add_student(students)
            print("\nReturning to the main menu.")
            continue
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_students(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Invalid option. Choose 1-5 or type ESC to exit.")

    save_students(students)
    print("Goodbye.")


if __name__ == "__main__":
    main()