
# 1. Add Student
# 2. View Student
# 3. Check Result
# 4. Exit

students = {}

while True:
    print("\n----------------Student manager App---------------------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")
    
    choice  = input("Enter your choice: ")
    
    # Add student
    if choice == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Student Marks: "))
        students[name] = marks
        print(f"{name} Added Successfully!")

    # View student
    elif choice == "2":
        if not students:
            print("No students found!")
        else:   
            for name, marks in students.items():
                print(f"Name: {name}, Marks: {marks}")
            
    # Check Result
    elif choice == "3":
        name = input("Enter Student Name: ")
        
        if name in students:
            marks = students[name]
            
            if marks >= 40:
                print(f"{name} has passed with {marks} marks.")
            else:
                print(f"{name} has failed with {marks} marks.")
        else:
            print(f"{name} not found!")
    #exit
    elif choice == "4":
        print("GoodBye!")
        break
    else:
        print("Invalid choice! Please try again.")
    
    