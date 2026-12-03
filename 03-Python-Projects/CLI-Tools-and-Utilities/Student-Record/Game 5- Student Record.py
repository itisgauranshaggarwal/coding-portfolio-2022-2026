class Student:
    def __init__(self, name, class_name, admin_number):
        self.name = name
        self.class_name = class_name
        self.admin_number = admin_number

def save_to_file(file_path):
    with open(file_path, 'w') as file:
        for student in std_name:
            file.write(f"{student.name},{student.class_name},{student.admin_number}\n")

def load_from_file(file_path):
    try:
        with open(file_path, 'r') as file:
            for line in file:
                data = line.strip().split(',')
                student = Student(data[0], data[1], data[2])
                std_name.append(student)
    except FileNotFoundError:
        # Handle the case where the file doesn't exist yet
        pass

def add_student():
    name = input("Enter student name: ")
    class_name = input("Enter student class: ")
    admin_number = input("Enter student admin number: ")
    student = Student(name, class_name, admin_number)
    std_name.append(student)
    print(f"{name} added successfully!\n")

def delete_student():
    name_to_delete = input("Enter the name of the student to delete: ")
    for student in std_name:
        if student.name.lower() == name_to_delete.lower():
            std_name.remove(student)
            print(f"{name_to_delete} deleted successfully!\n")
            return
    print(f"Student with the name {name_to_delete} not found.\n")
def view_student_profile():
    admin_number_to_view = input("Enter the admin number of the student to view profile: ")
    for student in std_name:
        if student.admin_number.lower() == admin_number_to_view.lower():
            print("\nStudent Profile:")
            print(f"Name: {student.name}")
            print(f"Class: {student.class_name}")
            print(f"Admin Number: {student.admin_number}\n")
            return
    print(f"Student with the admin number {admin_number_to_view} not found.\n")

def edit_student_profile():
    admin_number_to_edit = input("Enter the admin number of the student to edit profile: ")
    for student in std_name:
        if student.admin_number.lower() == admin_number_to_edit.lower():
            print("Enter new information (leave blank to keep the current value):")
            student.name = input(f"New Name ({student.name}): ") or student.name
            student.class_name = input(f"New Class ({student.class_name}): ") or student.class_name
            student.admin_number = input(f"New Admin Number ({student.admin_number}): ") or student.admin_number
            print(f"{student.name}'s profile updated successfully!\n")
            return
    print(f"Student with the admin number {admin_number_to_edit} not found.\n")


# File path for saving and loading data
file_path = "student_data.txt"

# Load existing data from the file
std_name = []
load_from_file(file_path)
print("\nStudent Record\n\n")
print("Management Menu:\n")
while True:
    print("1. Add A Student\n"
          "2. Delete a student\n"
          "3. View a student profile (Enter Admin Number)\n"
          "4. Edit a student profile (Enter Admin Number)\n"
          "5. Save and Exit\n\n")

    choice = input("Enter num 1-5: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        delete_student()
    elif choice == '3':
        view_student_profile()
    elif choice == '4':
        edit_student_profile()
    elif choice == '5':
        # Save data to the file before exiting
        save_to_file(file_path)
        print("Data saved. Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.\n")
