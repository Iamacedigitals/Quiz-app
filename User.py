from data import students as data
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
class Student:
    def __init__(self, matric):
        self.name = None
        self.matric = matric
        self.student_data = None
        self.department = None
        self.level = None
    def getData(self):
        for department in data:
            for level in data[department]:
                if self.matric in data[department][level]:
                    for matric in data[department][level]:
                        if int(matric) == self.matric:
                            self.student_data = data[department][level][matric]
                            return True
                else:
                    return False
        # Pls use comprehensions abeg 
        return self.student_data
    def parseData(self):
        if type(self.student_data) == dict:
            self.department = self.student_data["department"]
            self.level = self.student_data["level"]
            self.name = self.student_data["name"]
        elif self.student_data == None:
            return False
        print("Test")
    def getStudentInfo(self):
        if self.student_data != None:
            return f"""
Profile Found !!

Full name: {self.name}
Matric: {self.matric}
Department: {self.department}
Level: {self.level}
        """
        else:
            return False
    def createProfile(self):
        query = input("Profile not found: Would you like to create a new profile. Input [Y->Yes / N->No] ").lower()
        if query == "y":
            name = input("Input Full name [Surname First] >> ")
            level = int(input("Your Level: "))
            matric = int(input("Your Matric: "))
            department = input("Input Department: ")
            faculty = input("Your faculty: ").lower()
            data[faculty][str(level)][matric] ={"name": name, "level": level, "matric": matric, "department": department}
            print("Profile Created !! You can now log in")
            return True
        else:
            return False
    def startTest():


                        
newStudent = Student(matric)
if newStudent.getData() == False:
    print("Student not found")
    newStudent.createProfile()
    if newStudent.createProfile == False:
        print("Thanks for using the app. Try and login")    
elif newStudent.getData() == True:
    newStudent.getData()
    newStudent.parseData()
    print(newStudent.getStudentInfo())




# class Lecturer: