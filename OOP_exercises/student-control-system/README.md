# Student Control System

A Python command-line application designed to manage student records, track academic performance, and generate academic reports through an interactive terminal interface.

Originally developed using procedural programming and dictionary-based data structures, the application was later refactored using Object-Oriented Programming (OOP) to improve code organization, maintainability, and separation of responsibilities while preserving its original functionality. 

## Features

- Register students and their academic information.
- Display student records in formatted tables.
- Calculate individual and overall academic averages.
- Identify the top three highest-performing students.
- Identify students who failed one or more subjects.
- Remove student records with user confirmation.
- Import and export student records using CSV files
- Convert CSV data into Student objects after importing them.
- Convert Student objects to dictionaries for CSV export.
- Validate user input and prevent duplicate student registrations.
- Provide an interactive, menu-driven interface.

## Technologies Used

- **Python 3.12** — Core application development.
- **Object-Oriented Programming (OOP)** — Class-based student representation and behavior.
- **CSV** — Data storage and retrieval.
- **Regular Expressions (re)** — Input validation.
- **Pathlib** — File and directory management.
- **Git and GitHub** — Version control.

## Object-Oriented Design

The application was refactored from a dictionary-based implementation to an object-oriented design.

### Student Class

The `Student` class, defined in `classes.py`, represents an individual student and encapsulates their academic information.

Each instance contains:

- Full name
- Section
- Spanish grade
- English grade
- Social Sciences grade
- Science grade

The class also implements methods to manage behavior directly associated with each student.

| Method | Responsibility |
|---|---|
| `__init__()` | Initializes student attributes and converts grades to numeric values. |
| `calculate_gpa()` | Calculates the student's average grade. |
| `failed_subjects()` | Identifies subjects with grades below 60. |
| `student_to_dict()` | Converts a student instance into a dictionary for CSV export. |

### Separation of Responsibilities

The application distinguishes between **individual student behavior** and **system-level operations**.

Individual operations, such as calculating a student's GPA or identifying failed subjects, are implemented as methods of the `Student` class.

Operations involving the student collection, such as ranking students, calculating the overall GPA, and managing records, remain in the application modules.

This separation allows student-specific logic to be reused without duplicating it across the application.

### CSV Serialization and Deserialization

The application stores student records as a list of `Student` objects during execution.

When importing CSV data, each row is converted into a `Student` instance:

```python
student = Student(
    row['full_name'],
    row['section'],
    row['spanish'],
    row['english'],
    row['social_sciences'],
    row['science']
)
```

When exporting data, each object is converted into a dictionary using:

```python
student.student_to_dict()
```

This allows the application to maintain an object-oriented internal representation while remaining compatible with CSV files.

## Project Structure

```text
student-control-system/
│
├── main.py
├── menu.py
├── actions.py
├── classes.py
├── data.py
├── validations.py
├── README.md
│
└── screenshots/
    ├── menu.png
    ├── student-records.png
    ├── top-three.png
    └── academic-averages.png
```

### Module Responsibilities

| Module | Description |
|---|---|
| `main.py` | Application entry point. |
| `menu.py` | Menu display, navigation, and user interaction. |
| `actions.py` | Student management and collection-level academic operations. |
| `classes.py` | `Student` class definition and student-specific methods. |
| `data.py` | CSV import, export, and file management. |
| `validations.py` | Input validation and duplicate detection. |

## Screenshots

### Main Menu

![Main Menu](screenshots/main-menu.png)

### Student Records

![Student Records](screenshots/student-records.png)

### Top Three Students

![Top Three Students](screenshots/top-three.png)

### Academic Averages

![Academic Averages](screenshots/academic-averages.png)


## Getting Started

### Prerequisites

- Python 3.12 or later
- Git (optional)
- Windows (current implementation)

No external Python libraries are required.

### Installation

Clone the repository:

```bash
git clone https://github.com/orianarod/student-control-system.git
```

Navigate to the project directory:

```bash
cd student-control-system
```

Run the application:

```bash
python main.py
```
### Data Persistence

Student records are stored in memory while the application is running.

To preserve records between sessions, users can export them to CSV files and import them when needed.

The application uses a directory named `Student Files` in the user's home directory to manage CSV files.

## Project Evolution

This project was initially developed as part of the Python Fundamentals curriculum at Lyfter.

The original implementation used functions, modules, dictionaries, and CSV files to manage student information.

During the Object-Oriented Programming module, the application was refactored to introduce a `Student` class and replace dictionary-based student records with objects.

The refactoring focused on:

- Representing student information through class instances.
- Moving student-specific calculations into instance methods.
- Updating existing functions to interact with object attributes.
- Implementing conversion between objects and dictionaries for CSV compatibility.
- Preserving the application's existing student management and academic reporting features.

This exercise provided practical experience in refactoring an existing application while introducing object-oriented design principles.

**Original implementation:** [Student Control System — Python Fundamentals](https://github.com/orianarod/student-control-system)

## Learning Outcomes

This project demonstrates practical experience with:

- Object-oriented programming and class design.
- Encapsulation of related data and behavior.
- Modular programming and separation of concerns.
- Refactoring existing code.
- Python lists, dictionaries, and object instances.
- Input validation and exception handling.
- CSV serialization and deserialization.
- Data sorting, filtering, and calculations.
- Command-line interface development.
- Git and GitHub version control.

## Author

Developed by [Oriana Rodríguez](https://github.com/orianarod).