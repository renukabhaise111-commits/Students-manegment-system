
import csv
import os

FILE_NAME = "students.csv"
FIELDS = ["ID", "Name", "Class", "Contact No", "Address"]

# Create file with headers
file = open(FILE_NAME, "a", newline="")
file.close()

file = open(FILE_NAME, "r", newline="")
first_line = file.readline()
file.close()

if first_line == "":
    file = open(FILE_NAME, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(FIELDS)
    file.close()

while True:
    print("\n***** Student Management System *****")
    print()
    print("1. Add Student")
    print("2. Update Student")
    print("3. View Students")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # 1. ADD STUDENT
    if choice == "1":
        students = []

        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        contact = input("Enter Contact No: ")
        exists = False

        for s in students:
            if s[0] != "ID" and s[3] == contact:
                exists = True

        if exists:
            print("A student with this Contact No already exists.")
        else:
            student_id = input("Enter Student ID: ")
            name = input("Enter Name: ")
            student_class = input("Enter Class: ")
            address = input("Enter Address: ")

            file = open(FILE_NAME, "a", newline="")
            writer = csv.writer(file)
            writer.writerow([student_id, name, student_class, contact, address])
            file.close()

            print("Student added successfully!")

    # 2. UPDATE STUDENT
    elif choice == "2":
        students = []

        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        contact = input("Enter Contact No to update: ")
        found = False

        for s in students:
            if s[0] != "ID" and s[3] == contact:
                found = True

                new_id = input("Enter new Student ID (" + s[0] + "): ")
                if new_id != "":
                    s[0] = new_id

                new_name = input("Enter new Name (" + s[1] + "): ")
                if new_name != "":
                    s[1] = new_name

                new_class = input("Enter new Class (" + s[2] + "): ")
                if new_class != "":
                    s[2] = new_class

                new_contact = input("Enter new Contact No (" + s[3] + "): ")
                if new_contact != "":
                    s[3] = new_contact

                new_address = input("Enter new Address (" + s[4] + "): ")
                if new_address != "":
                    s[4] = new_address

        if found:
            file = open(FILE_NAME, "w", newline="")
            writer = csv.writer(file)
            writer.writerows(students)
            file.close()

            print("Student record updated successfully!")
        else:
            print("Contact No not found.")

    # 3. VIEW STUDENTS
    elif choice == "3":
        students = []

        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        print("\n--- Student Records ---")

        if len(students) == 1:
            print("No records found.")
        else:
            for s in students:
                if s[0] != "ID":
                    print(
                        "ID:", s[0],
                        "| Name:", s[1],
                        "| Class:", s[2],
                        "| Contact No:", s[3],
                        "| Address:", s[4]
                    )

        print("\nOpening records in WPS Office...")
        os.startfile(FILE_NAME)

    # 4. DELETE STUDENT
    elif choice == "4":
        students = []

        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        contact = input("Enter Contact No to delete: ")
        new_students = []
        found = False

        for s in students:
            if s[0] != "ID" and s[3] == contact:
                found = True
            else:
                new_students.append(s)

        if found:
            file = open(FILE_NAME, "w", newline="")
            writer = csv.writer(file)
            writer.writerows(new_students)
            file.close()

            print("Student deleted successfully!")
        else:
            print("Contact No not found.")

    # 5. EXIT
    elif choice == "5":
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
