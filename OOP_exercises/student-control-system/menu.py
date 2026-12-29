import data, actions
from validations import is_yes

#design and print menu layout
def display_menu():
    #printing top border of the menu
    print(f"┌{'─'*50}┐")
    print(f"│{'MENU':^50}│")
    #printing menu options
    print(f"│{1:>5}{" ":>5}{'Add new students':<40}│")
    print(f'│{2:>5}{" ":>5}{"List students' information ":<40}│')
    print(f'│{3:>5}{" ":>5}{"Show top 3 students (Highest GPA) ":<40}│')
    print(f'│{4:>5}{" ":>5}{"Show students' GPA ":<40}│')
    print(f'│{5:>5}{" ":>5}{"Show students who failed":<40}│')
    print(f'│{6:>5}{" ":>5}{"Remove student":<40}│')
    print(f'│{7:>5}{" ":>5}{"Export system data to CSV file":<40}│')
    print(f'│{8:>5}{" ":>5}{"Import data from CSV file":<40}│')
    print(f'│{9:>5}{" ":>5}{"Exit system":<40}│')
    print(f"└{'─'*50}┘")

#requests user input to select an option
def select_option():

    while True: 

        try:
            option = int(input("Select an option: ").strip())
            
            if option<1 or option>9:
                raise ValueError(f"{option} is not a valid option")
            
            return option
        
        except ValueError as error:
            print(error)

def menu():
    
    student_records=[]    

    try:
        while True:        

            display_menu()
            option=select_option()

            match option:
                case 1: ## add students
                    student_records=actions.add_new_students(student_records)
                case 2: ## display students
                    actions.display_students_info(student_records)
                case 3: ## show top 3
                    actions.show_top_three(student_records)
                case 4: ## show students gpa
                    actions.show_gpa(student_records)
                case 5: ## show students who failed
                    actions.show_failed_students(student_records)
                case 6: ## remove students
                    student_records=actions.remove_student(student_records)
                case 7: ##export students data to file
                    data.export_data_to_csv(student_records)
                case 8: ##import data from csv file
                    print('Would you like to append the data to the existing data?')
                    print('If you choose N any unsaved record will be removed')
                    if is_yes():
                        student_records=data.import_data_from_csv(True,student_records)
                    else:
                        student_records=data.import_data_from_csv(False)
                case 9:
                    actions.exit_system(student_records)

            if option in [2,3,4,5,6]:
                input("Press enter to continue to menu...")

    except Exception as error:
            actions.exit_system(student_records)

