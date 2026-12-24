
students = []

while True:
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        student_name = input("Enter Student Name: ")
        student_id = input("Enter Student ID: ")

        student = {"name": student_name, "id": student_id}
        students.append(student)

        print("Student Added Successfully!")

    elif choice == 2:
        if not students:
            print("No Students Available")
        else:
            print("\n----- STUDENT LIST -----")

            for student in students:
                print("Name:", student["name"])
                print("ID:", student["id"])

    elif choice == 3:
        search_id = input("Enter Student ID to Search: ")
        found = False

        for student in students:
            if student["id"] == search_id:
                print("Student Found!")
                print("Name:", student["name"])
                print("ID:", student["id"])
                found = True
                break

        if not found:
            print("Student Not Found")

    elif choice == 4:
        delete_id = input("Enter Student ID to Delete: ")
        found = False

        for student in students:
            if student["id"] == delete_id:
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found")

    elif choice == 5:
        print("Thank you for using Student Record Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")
