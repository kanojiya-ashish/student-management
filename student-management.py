def add_student():
    name = input("Enter your name: ")
    roll = input("Enter your roll number: ")
    marks = input("Enter your marks (out of 100): ")

    with open("students.txt", "a") as file:
        file.write(f"{name},{roll},{marks}\n")

    print("Student added successfully\n")


def view_student():
    try:
        with open("students.txt", "r") as file:
            print("\n----- Student Records -----")
            for line in file:
                name, roll, marks = line.strip().split(",")
                print(f"Name: {name} | Roll: {roll} | Marks: {marks}")
            print()
    except FileNotFoundError:
        print("File not found\n")


def search_student():
    search_roll = input("Enter the roll number you want to search: ")
    found = False

    with open("students.txt", "r") as file:
        for line in file:
            name, roll, marks = line.strip().split(",")

            if roll == search_roll:
                status = "PASS" if int(marks) >= 40 else "FAIL"
                print(f"\nName: {name}")
                print(f"Marks: {marks}")
                print(f"RESULT: {status}\n")
                found = True
                break

    if not found:
        print("Student not found\n")


def main():
    while True:
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by roll number")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Exiting... Bye 👋")
            break
        else:
            print("Invalid choice. Please try again\n")


main()
