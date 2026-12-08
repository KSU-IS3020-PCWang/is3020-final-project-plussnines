"""AI-assisted reference implementation of a CSV assignment tracker."""

import csv
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile

DATA_FILE = Path(__file__).with_name("assignments.csv")
FIELDS = ("title", "course", "due_date")


def load_assignments(path):
    """Read saved assignments, or return an empty list on first launch."""
    try:
        with path.open(encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file, strict=True)
            if reader.fieldnames != list(FIELDS):
                raise ValueError("The CSV must have title, course, and due_date columns.")
            assignments = []
            for row in reader:
                if None in row or any(not row[field] for field in FIELDS):
                    raise ValueError(f"Incomplete CSV record near line {reader.line_num}.")
                date.fromisoformat(row["due_date"])
                assignments.append(row)
            return assignments
    except FileNotFoundError:
        return []


def save_assignments(path, assignments):
    """Write a complete replacement before replacing the saved file."""
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", newline="", dir=path.parent, delete=False
    ) as file:
        temporary = Path(file.name)
        try:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(assignments)
            file.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def prompt_required(label):
    """Keep asking until the user provides nonblank text."""
    while True:
        value = input(label).strip()
        if value:
            return value
        print("Please enter a value.")


def prompt_due_date():
    """Check that a due date exists and uses YYYY-MM-DD."""
    while True:
        value = input("Due date (YYYY-MM-DD): ").strip()
        try:
            if date.fromisoformat(value).isoformat() == value:
                return value
        except ValueError:
            pass
        print("Enter a valid date in YYYY-MM-DD format.")


def add_assignment(path, assignments):
    """Collect one assignment and add it only after a successful save."""
    assignment = {
        "title": prompt_required("Assignment title: "),
        "course": prompt_required("Course: "),
        "due_date": prompt_due_date(),
    }
    try:
        save_assignments(path, [*assignments, assignment])
    except OSError as error:
        print(f"Could not save the assignment: {error}")
        return
    assignments.append(assignment)
    print("Assignment saved.")


def list_assignments(assignments):
    """Display assignments with the earliest due date first."""
    if not assignments:
        print("No assignments saved yet.")
        return
    for number, item in enumerate(
        sorted(assignments, key=lambda item: item["due_date"]), start=1
    ):
        print(f'{number}. {item["due_date"]} | {item["course"]} | {item["title"]}')


def main(path=DATA_FILE):
    """Load saved assignments and run the interactive menu."""
    try:
        assignments = load_assignments(path)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load assignments: {error}")
        return

    while True:
        print("\nStudent Assignment Tracker")
        print("1. Add assignment\n2. List assignments\n3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_assignment(path, assignments)
        elif choice == "2":
            list_assignments(assignments)
        elif choice == "3":
            print("Goodbye.")
            return
        else:
            print("Choose 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
