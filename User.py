import json 
from Modules import *
from test_question import *
name = input("Enter Your full name to begin(first name, Last name): ")

print(f"""
Welcome {name}:
This is just a trial in building a full app for ui's quiz systems... it is specifically aimed at solving the online test problems and inefficiencies
The online test will be done on this algorithm before implemeted on a large scale webform or app form
Check out this app and drop a review in my dm. Whatsapp +234 9019437708
Try out a quiz session on phy101, try to intentionally get and miss some questions(i know say you na boss but abeg try miss like one or two)
Lets first give it a try so that we can know what to improve on
""")


matric = int(input("Your matric to continue: "))
                        
newStudent = Student(matric)
if newStudent.getData() == False:
    print("Student not found")
    new_profile = newStudent.createProfile()
    if new_profile == True:
        print("Profile Created")
        newStudent.getData()
        newStudent.parseData()
        print(newStudent.getStudentInfo())
        newTest = Test()
        newTest.startTest()
elif newStudent.getData() == True:
    newStudent.getData()
    newStudent.parseData()
    print(newStudent.getStudentInfo())
    newTest = Test()
    newTest.startTest()