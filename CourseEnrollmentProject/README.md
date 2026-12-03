# Course Enrollment System

A small Flask web application for submitting course enrollment requests and calculating course fees with an optional discount coupon.

## Features

- Enroll in Python Programming, Software Testing, or SQL Fundamentals.
- Validate the student's name, email address, and course selection.
- Apply the `SAVE10` coupon for a 10% discount.
- Display the enrollment details and final amount, or an explanatory validation error.

## Course fees

| Course | Fee |
| --- | ---: |
| Python Programming | Rs. 5,000 |
| Software Testing | Rs. 3,000 |
| SQL Fundamentals | Rs. 999 |

The `SAVE10` coupon requires a minimum course fee of Rs. 1,000.

## Requirements

- Python 3
- Flask

## Run locally

From the `CourseEnrollmentProject` directory, install Flask and start the app:

```powershell
python -m pip install Flask
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in a browser to use the enrollment form.

## Project structure

```text
CourseEnrollmentProject/
├── app.py
├── README.md
└── templates/
    └── index.html
```

Enrollment data is displayed after submission; this sample app does not store enrollments.
