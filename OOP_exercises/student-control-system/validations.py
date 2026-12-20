#adding regular expressions modules for validation
from students import Student
import re

#Validates if a grade is a value between 1-100 and prompts
#the user until a valid value is introduced

def grade_value(subject):
    while True:
        try:
            grade=float(input(f'{'':>5}{subject} grade: ').strip())

            if grade<0 or grade>100:
                raise ValueError('Grades must be numbers between 0 and 100.')
            
            return grade
        
        except ValueError as error:
            print(f'{error} Try again:')

#Validates if the provided name only contains characters and is not blank
#prompts the user until an admissible value is added.
def is_name_valid():
    pattern=r"^[A-Za-z]+(?:\s[A-Za-z]+)+$"
    try:
        full_name=input(f'{'':>5}Full name: ').strip().upper()
        if not full_name:
            raise ValueError("Name must not be blank.")
        if not re.match(pattern, full_name):
            raise ValueError("Name format must include First Name and last name and must not contain numbers or special characters.")
        return full_name
    
    except ValueError as error:
            raise ValueError(error)


            

#Validates that the section has a valid format
#prompts the user until an admissible value is added.
def is_section_valid():
    pattern=r"^\d{2}+\w{1}$"

    while True:
        try:
            section=input(f'{'':>5}Section: ').strip().upper()
            if not re.match(pattern,section):
                raise ValueError("Invalid section. Format must be 10A, 11B, etc")

            return section
        
        except ValueError as error:
            raise ValueError(error)


def student_exists(student_records, student, reading_from_file=False):

    try:
        new_student=student.student_to_dict()
        for existent_student in student_records:
            
            existent_student=existent_student.student_to_dict()

            if (new_student['full_name']==existent_student['full_name'] and new_student['section']==existent_student['section']):
                if reading_from_file:
                    return True
                elif student_exists:
                    raise ValueError(f'Student {student.name} already exists in section {student.section}.')
        

                
    except ValueError as error:
        raise error


def is_yes():
    while True:
        try:
            user_answer=input('(Y/N):').strip().upper()

            if user_answer=='Y':
                return True
            elif user_answer=='N':
                return False
            else:
                raise ValueError('Enter Y for YES or N for NO.')
        except ValueError as error:
            print(error)


