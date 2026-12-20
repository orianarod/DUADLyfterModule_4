# Student Control System

A command-line application developed in Python to manage student records, track academic performance, and generate academic reports through an interactive terminal interface.

## Overview

The Student Control System simplifies student record management by allowing users to register students, store grades, calculate academic averages, and analyze academic performance.

The application follows an OOP modular design that separates user interaction, business logic, input validation, classes and data persistence to improve code readability and maintainability. 

## Features

- Register students and their academic information.
- Display student records in formatted tables.
- Calculate individual and overall academic averages.
- Identify the top three highest-performing students.
- Identify students who failed one or more subjects.
- Remove student records with user confirmation.
- Import and export student records using CSV files.
- Validate user input and prevent duplicate student registrations.
- Provide an interactive, menu-driven interface.

## Technologies Used

- **Python** — Core application development.
- **CSV** — Data storage and retrieval.
- **Regular Expressions (re)** — Input validation.
- **Pathlib** — File and directory management.
- **Git and GitHub** — Version control.

## Project Structure

student-control-system/
├── screenshots/
│   ├── main-menu.png
│   ├── student-records.png
│   ├── top-three.png
│   └── academic-averages.png
├── main.py
├── menu.py
├── actions.py
├── classes.py
├── data.py
├── validations.py
└── README.md

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point |
| `menu.py` | User interface and navigation |
| `actions.py` | Student management and academic calculations |
| `data.py` | CSV import, export, and file management |
| `validations.py` | Input validation and duplicate detection |
| `classes.py` | Class Student definition |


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

## Technical Implementation

The application uses Python lists and dictionaries to manage student records during execution. CSV files provide data persistence between sessions.

Input validation is implemented using regular expressions, conditional statements, and exception handling. Academic reports are generated through data sorting, filtering, and numerical calculations.

The modular architecture separates responsibilities across individual Python files, allowing components to be maintained and extended independently.

## Learning Objectives

This project demonstrates practical application of:

- Object-Oriented Programming
- Modular programming and separation of concerns.
- Python data structures.
- Exception handling.
- File handling and data persistence.
- Input validation using regular expressions.
- Data processing, sorting, and filtering.
- Command-line interface development.

## Author

Developed by [Oriana Rodríguez](https://github.com/orianarod).