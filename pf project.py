import json

students=[]
file_name = "students_data.json"

def load_students():
    global students
    try:
        with open(file_name, 'r') as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        students = []

def save_students():
    with open(file_name, 'w') as file:
        json.dump(students, file, indent=4)

def add_student():#for adding a student
    print("\n---Add a student!---")
    name=str(input("Enter student name:"))
    age=int(input("Enter student age:"))
    roll_number=input("Enter student roll_number:")
    course=str(input("Enter course name:"))
    student={
        'name':name,
        'age':age,
        'roll_number':roll_number,
        'course':course,
          }
    students.append(student)
    save_students()  # Save to file
    print(f"Student:{name} has been added successfully!")

def display_student():#for displaying students
    print("\n---Display students!---")
    if not students:
        print("No students found.")
        return
    for student in students:
        print(f"\nStudent:{student['name']},\nAge:{student['age']},"
          f"\nRoll Number:{student['roll_number']},\nCourse:{student['course']}")

def search_student():
    print("\n---Search student!---")
    if not students:
        print("No students found.")
        return
    roll_no=input("Enter roll number:")
    for student in students:
        if student['roll_number']==roll_no:
             print(f"\nStudent:{student['name']},\nAge:{student['age']},"
          f"\nRoll Number:{student['roll_number']},\nCourse:{student['course']}")
             return
    print("Student not found!")

def delete_student():
    print("\n---Delete a Student!---") 
    if not students:
        print("No students found!")
        return
    roll_num=input("Enter roll number:")
    for i,student in enumerate(students):
        if student['roll_number']==roll_num:
            students.pop(i)
            save_students()  # Save to file after deletion
            print("Student removed!")
            return
    print("Student not found!")

def main_menu():
    load_students()  # Load from file at start
    print("\n===Main Menu===")
    while True: 
        print("\n===Student Management System===")
        print("\n1.Add a Student.")
        print("\n2.Display Students.")
        print("\n3.Search a student.")
        print("\n4.Delete a student.")
        print("\n5.Exit")

        choice=int(input("Choose your option from 1-5:"))
        if choice==1:
            add_student()
        elif choice==2:
            display_student()
        elif choice==3:
            search_student()
        elif choice==4:
            delete_student()
        elif choice==5:
            print("thanks for using this system.")
            break
        else:
            print("Wrong input!")

main_menu()