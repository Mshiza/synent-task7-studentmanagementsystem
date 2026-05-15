# 🎓 Student Management System (OOP + JSON Persistence)

A Command-Line Interface (CLI) based Student Management System built using Python and Object-Oriented Programming (OOP) principles.

This application allows users to manage student records efficiently with persistent file storage using JSON.

Developed as part of the Synent Technologies Python Development Internship.

---

## 🚀 Features

- Add new student
- View all students
- Update student information
- Delete student record
- Search student by name
- Sort students by course
- Automatic unique ID generation
- Persistent storage using JSON
- Clean OOP-based architecture
- Structured CLI interface

---

## 🏗️ Architecture

The system is structured using a `StudentManager` class.

### Key Methods

- `__init__()` → Initializes system and loads data
- `load_students()` → Reads data from JSON file
- `save_students()` → Saves data to JSON file
- `generate_student_id()` → Auto-generates unique IDs
- `add_student()` → Adds new student record
- `view_students()` → Displays all students
- `update_student()` → Updates existing student
- `delete_student()` → Removes student record
- `search_student()` → Finds students by name
- `sort_by_course()` → Displays students sorted by course
- `run()` → Controls the menu-driven interface

The system follows clean separation of concerns and modular programming practices.

---

## 💾 Data Storage

Student records are stored in:
