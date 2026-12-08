# Student Assignment Tracker

**Student:** Phil Asamoah  
**GitHub username:** plussnines  
**Course:** IS 3020 Application Development I

This command-line application lets students save assignments and view them in due-date order. Each assignment has a title, course, and due date.

## Run

Use Python 3.8 or newer. Open this folder in PyCharm and run `assignment_tracker.py`, or run `python3 assignment_tracker.py` from the folder. No third-party packages are needed.

Choose 1 to add an assignment, 2 to list assignments, or 3 to exit. Enter dates as YYYY-MM-DD. The program creates `assignments.csv` beside the script when an assignment is first saved. It reloads this file on start. The CSV header is `title,course,due_date`.

## Check that it works

Add a sample assignment such as Report Draft for IS 3020 with a due date of 2026-12-09. List it, exit, restart, and list again. Try an invalid date such as 2026-02-30 to see the validation prompt. The application was exercised with automated command-line input.
