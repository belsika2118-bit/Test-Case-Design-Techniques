# Course Enrollment System

A Flask application for enrolling in a course and calculating the fee with an optional discount coupon.

## Features

- Courses: Python Programming (Rs. 5,000), Software Testing (Rs. 3,000), and SQL Fundamentals (Rs. 999).
- Validates the student's name, email address, and course selection.
- Applies the `SAVE10` coupon for 10% off courses costing at least Rs. 1,000.
- Shows the enrollment details and final amount after a valid submission.

## Requirements

- Python 3
- Flask

## Run locally

From the repository root:

```powershell
python -m pip install -r requirements.txt
python .\CourseEnrollmentProject\app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

The app does not persist enrollment submissions. See [CourseEnrollmentProject/README.md](CourseEnrollmentProject/README.md) for project details.
