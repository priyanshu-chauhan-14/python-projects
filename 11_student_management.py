# Create a student management program using functions for registration, displaying details and calculating results.
student = {}
count = 0

# Register the student
def register():
    marks = []
    sname = input("Enter the name of the student : ")
    roll = int(input("Enter the roll number of the student : "))
    course = input("Enter the course of the student : ")
    age  = int(input("Enter the age of the student : "))
    for i in range(3):
        score = int(input(f"Enter the marks of subject {i+1} :"))
        marks.append(score)

    student[sname] = {
        'name':sname,
        'roll':roll,
        'course':course,
        'age': age,
        'marks':marks

    }

# Displaying the details of student
def displaying():
    name = input("Enter the name : ")
    if(name in student):
        print(f"Student Name : {student[name]['name']}")
        print(f"Roll number : {student[name]['roll']}")
        print(f"Course : {student[name]['course']}")
        print(f"Age : {student[name]['age']}")
        print("Marks of Respective subject")
        i=1
        for score in student[name]['marks']:
            print(f"Subject{i} : {score}",end=" ")
            i+=1
        print(f"\nPercentage {calculatePercentage(name)}%")
    else:
        print(f"{name} does not exit.")

# calculating the percentage
def calculatePercentage(name):
    result=0
    for i in student[name]['marks']:
        result+=i 
    result/=3
    return result

# Remove student 
def removeStudent():
    name = input("Enter the name of student to remove : ")
    if(name in student):
        student.pop(name)
        print(f"{name} is removed.")
    else:
        print("Student does not exist.")

# Menu       
while(True):
    print("===============================================")
    print("STUDENT MANAGEMENT SYSTEM")
    choice = int(input("Enter your choice : \n1.Register \n2.Display \n3.Remove \n4.Exit "))
    match(choice):
        case 1: register()
        case 2: displaying()
        case 3: removeStudent()
        case 4: break
        case _: print("Invalid Input")
    print("===============================================")
print("===============================================")

   