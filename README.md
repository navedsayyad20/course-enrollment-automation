# Course Enrollment Automation (Playwright + Python)

## 📌 Project Overview

This project automates a simulated Course Enrollment Platform using the DemoQA practice website.
The automation covers end-to-end user flow including User Registration, Login Simulation, Course Browsing, Enrollment, Feedback Submission, and Admin CRUD operations.
Framework is built using Playwright with Python following Page Object Model (POM).

## 🎯 Project Goal

Automate a platform where users can Register & Login, Browse Courses, Enroll, Submit Feedback, and Admin manages courses.

## 🧪 Test Scenarios

1. User Registration - Fill form, submit, validate success message
2. Login Simulation - Using local storage, validate session
3. Browse Courses - Navigate sections, validate pages
4. Course Enrollment - Enroll and verify (mock)
5. Feedback Submission - Submit and verify response
6. Admin Management - Add and Delete records

## 🏗️ Framework Design

* Page Object Model (POM)
* Pytest Fixtures
* Reusable Methods
* JSON Test Data
* Screenshot on Failure

## 📂 Project Structure

course-enrollment-automation/
pages/
tests/
utils/
conftest.py
requirements.txt
README.md

## ⚙️ Tech Stack

Python, Playwright, Pytest

## 📦 Installation

pip install -r requirements.txt
playwright install

## ▶️ Run Tests

pytest -v

## 📸 Reports

Screenshots captured on failure (screenshots folder)

## ⚠️ Notes

DemoQA does not support real login or enrollment so flows are simulated.

## 👨‍💻 Author

Naved Sayyad (Still Learning 🚀)
