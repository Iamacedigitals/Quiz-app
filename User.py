import json 
from Modules import *
from test_question import *


name = input("Enter Your Custom Username, You will be referred to this in the entire prgoram: ")
global newTest
newTest = Test()

print(f"""
Welcome {name}:
This is just a trial in building a full app for ui's quiz systems... it is specifically aimed at solving the online test problems and inefficiencies
The online test will be done on this algorithm before implemeted on a large scale webform or app form
Check out this app and drop a review in my dm. Whatsapp +234 9019437708
Try out a quiz session on phy101, try to intentionally get and miss some questions(i know say you na boss but abeg try miss like one or two)
Lets first give it a try so that we can know what to improve on
""")

print("To Login: ")
matric = int(input("Your matric to continue: "))
query =  input("Are You a Student[S] or a Lecturer[L]: ").lower()
                        
test_status =  False
if query == "s": # Checks / Validates if the User is a Student or a lecturer
    newStudent = Student(matric)
    if newStudent.getData() == False:
        print("Student not found")
        new_profile = newStudent.createProfile()
        if new_profile == True:
            print("Profile Created")
            test_status = True 
            newStudent.getData()
            newStudent.parseData()
            print(newStudent.getStudentInfo())
            while test_status == True:
                query = input(f"""
Now lets get started {name}, 
Would you like to perform the various tasks: 
Start Test [S]:
Check results[R]:
Check Upcoming tests[U] : [To be edtitted after the lecturers have been added]
Exit Window[E]:

Your Input: __ """).upper()
                if query =="S":
                    newTest.startTest()
                    newTest.checkOptions()
                    newTest.uploadScore(matric=matric)
                elif query == "R":
                    newTest.checkScore(newStudent)
                elif query == "E":
                     test_status = False
    elif newStudent.getData() == True:
        test_status = True
        newStudent.getData()
        newStudent.parseData()
        print(newStudent.getStudentInfo())
        while test_status == True:
                    query = input("""
        Now lets get started, 
        Would you like to perform the various tasks: 
        Start Test [S]:
        Check results[R]:
        Check Upcoming tests[U] : [To be edtitted after the lecturers have been added]
        Exit Window[E]: >> 


        """).upper()
                    if query =="S":
                        newTest.startTest()
                        newTest.checkOptions()
                        newTest.uploadScore(matric=matric)
                    elif query == "R":
                        newTest.checkScore(newStudent)
                    elif query == "E":
                        test_status = False
elif query == "l":
    newLecturer = Lecturer(matric=matric)
    if newLecturer.checkData() == True:
         print("Profile found!! ")
         query = input(f"""
You are welcome {newLecturer.name}

Would you like to set some questions for you Students 
Type yes to continue and no to quit 
>> 
""").lower()
         if query == "yes" or query == "y":
              print("Lets get you Started.... ")
              newLecturer.setTest()
    elif newLecturer.checkData() == False:
        print("Sir with all due respect, You are a student")