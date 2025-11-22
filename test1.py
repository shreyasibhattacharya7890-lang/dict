student_data={}

def add_student():
    roll_no=input("Enter roll no: ")
    if roll_no in student_data:
        print("student already exist")
        return
    name=input("Enter student name: ")
    math=int(input("enter math marks"))
    science=int(input("enter science marks"))
    english=int(input("enter english marks"))

    student_data[roll_no]={
        "name":name,
       "marks":{ "math":math,
        "science":science,
        "english":english
    }}
    print("student added successfully")

def update_marks():
    roll_no=input("enter roll no:")
    if roll_no not in student_data:
        print("student does not exist")
        return
    print("current marks",student_data[roll_no]["marks"])
    math=int(input("enter updated math marks:"))
    science=int(input("enter updated science marks:"))
    english=int(input("enter updated english marks:"))

    student_data[roll_no]["marks"].update({"math":math,"science":science,"english":english})

    print("marks updated successfully")

def display_student():
    roll_no=input("enter roll no to display :")
    if roll_no not in student_data:
        print("student does not exist")
        return
    print("details of roll no",roll_no,":",student_data[roll_no])

def display_all():
    if not  student_data:
        print("student does not exist")
        return
    for roll_no , info in student_data.items():
        print(f" roll no: {roll_no} , name: {info['name']} , marks: {info['marks']}")

def delete_student():
    roll_no=input("enter roll no:")
    if roll_no not in student_data:
        print("student does not exist")
        return
    del student_data[roll_no]
    print("student deleted successfully")

def search_by_name():
    name=input("enter student name:")
    found=False
    for roll_no, info in student_data.items():
        if info["name"] == name:
            print(f"roll no :{roll_no} , name: {info['name']} , marks: {info['marks']}")
            found=True
    if not found:
        print("student does not exist")

def topper_each_subject():
    if not student_data:
        print("student record does not found")
        return
    subjects=["math","science","english"]
    for sub in subjects:
        topper=max(student_data.items(),key=lambda x: x[1]["marks"][sub])
        print(f"topper in {sub.capitalize()}:{topper[1]["name"]} ({topper[1]["marks"][sub]}marks)")
              
def  overall_topper():
    if not  student_data:
        print("student record does not found")
        return
    topper=max(student_data.items(),key=lambda x: sum(x[1]["marks"].values()))
    total_marks=sum(topper[1]["marks"].values())
    print(f"overall topper:{topper[1]["name"]} with total {total_marks} marks")
    
def menu():
    while True:
        print("\n---------STUDENT MARKS MANAGEMENT SYSTEM---------")
        print("1. add student ")
        print("2. update student ")
        print("3. display student ")
        print("4. display all  student ")
        print("5. delete student ")
        print("6. search student by name ")
        print("7. topper in each subject ")
        print("8. overall topper")
        print("9. exit")
        
        choice = input("enter your choice:")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            update_marks()
        elif choice == "3":
            display_student()
        elif choice == "4":
            display_all()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            search_by_name()
        elif choice == "7":
            topper_each_subject()
        elif choice == "8":
            overall_topper()
        elif choice == "9":
            print("exiting program")
            break
        else:
            print("INVALID CHOICE! PLEASE ENTER AGAIN ")
            
menu()

            

