from Fun_validations import validate_number,validate_text
students = []
def register_student():
    
        student_id = validate_number("Enter the student ID: ")
        name = validate_text("Enter the student name: ")
        age = validate_number("Enter student age: ")
        course = validate_text("Enter the student course: ")
        status_text = validate_text("Enter the status student (active/inactive): ")
        
        if status_text.lower()=="active":
            status=True
        else:
            status=False
            
        student={
                "Id": student_id,
                "Name":name,
                "Age":age,
                "Course": course,
                "Status": status_text
                }
        students.append(student)
        print("registered student")
    
    
def list_student():
        print("LIST OF ENROLLED STUDENTS. ")
    
        if len(students)== 0:
            print("unregistered student")
            return
        for student in students:
            print(f"""
                Id={student["Id"]}
                Name={student["Name"]}
                Edad={student["Age"]}
                curso={student["Course"]}
                estado={student["Status"]}
                """)
            
def search_student():
    
    search_id= validate_number("Enter ID student: ")
      
    found = False
    
    for student in students:
        if student["Id"]==search_id:
            print("student found")
            print(student)
            found = True
        if not found:
            print("student not found.")
            
def update_student():
    search_id = validate_number("Enter ID student: ")
    
    for student in students:
        if student["Id"]==search_id:
            print("student found.")
            
            student["Name"]=validate_text(
                "enter new name student: "
            )
            student["Age"]=validate_number ("Enter new age student")
            
            
            student["Course"]=validate_text("Enter new Course student: ")
            
            status_text= validate_text("Enter new status(active/inactive): ")
            
            if status_text.lower()=="active":
                student["status"]=True
            else:
                student["status"]=False
            print("student update")
            
            return
        
def delete_student():
    search_id=validate_number(" enter Id to delete: ")
    
    for student in students:
        if student["Id"]== search_id:
            student.remove(student)
            print("student delete: ")
            return
def show_menu():
        print("""
    STUDENT MANAGEMENT SYSTEM RIWI.
    
    (1) REGISTER STUDENT

    (2) LIST STUDENT

    (3) SEARCH STUDENT

    (4) UPDATE STUDENT

    (5) DELETE STUDENT
    
    (6) EXIT
    """)
option=""

while option !="6":
    show_menu()
    option=input("Choose option: ")
    
    if option=="1":
        register_student()
    
    elif option=="2":
        list_student()
        
    elif option=="3":
        search_student()
        
    elif option=="4":
        update_student()
        
    elif option=="5":
        delete_student()
        
    elif option=="6":
        print("program finished")
    else:
        print("invalid option")        
        
    
    