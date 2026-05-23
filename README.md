# Music Studio Management CLI

A professional Python and SQLite Command-Line Interface (CLI) application built to manage a music academy or private teaching studio.

## 🚀 Features
- **Student Management:** Securely add new students with customizable baseline fees and instruments.
- **Lesson Tracking:** Log completed lessons linked dynamically to students via relational Foreign Keys.
- **SQL Injection Prevention:** Fully secured utilizing parameterized queries (`?` placeholders).
- **Financial Analytics:** Live aggregation calculations using SQL's `SUM` function.
- **Data Export:** Integrated with Pandas to export database relational joins directly to custom CSV spreadsheets.

## 🛠️ Architecture
The project strictly follows a clean **2-Tier Architecture** separation of concerns:
- `project_database.py`: Handles all structural schema setups, connections, transaction logic, and query executions.
- `app.py`: Acts as the presentation layer managing user inputs, terminal interface flows, and data output formatting.

## 🗄️ Database Schema
- **students:** `id` (PK), `student_name`, `email`, `fee`, `instrument`.
- **lessons:** `id` (PK), `student_id` (FK), `lesson_date`, `earning`, `lesson_theme`, `repertoire`.