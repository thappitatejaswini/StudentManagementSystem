students = []

while True:
    print("\n1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4.Delete Student")
    print("5.Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter Name: ")
        roll = input("Enter Roll No: ")
        students.append([name, roll])
        print("Student Added Successfully")

    elif choice == 2:
        for s in students:
            print("Name:", s[0], "Roll No:", s[1])

    elif choice == 3:
        roll = input("Enter Roll No: ")
        found = False

        for s in students:
            if s[1] == roll:
                print("Name:", s[0])
                found = True

        if not found:
            print("Student Not Found")

    elif choice == 4:
        roll = input("Enter Roll No: ")

        for s in students:
            if s[1] == roll:
                students.remove(s)
                print("Student Deleted")
                break

    elif choice == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
