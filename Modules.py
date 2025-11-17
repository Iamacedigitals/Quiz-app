import json
# from data import students as data
# this module is and application package package for the students and the lecturer
# Contains the Student class and the lecturer class

with open("Data/students.json", "r") as f:
    data = json.load(f)
with open("Data/test_questions.json", "r") as f2:
    questions = json.load(f2)
with open("Data/lecturer.json", "r") as lecturer:
    lecturers = json.load(lecturer)

class Student:
    def __init__(self, matric):
        self.studentData = data
        self.name = None
        self.matric = matric
        self.student_data = None
        self.department = None
        self.level = None
    def getData(self):
        for department in data:
            for level in data[department]:
                if str(self.matric) in data[department][level]:
                    for matric in data[department][level]:
                        if matric == str(self.matric):
                            self.student_data = data[department][level][matric]
                    return True
                else: return False
        # Pls use comprehensions abeg 
    def parseData(self):
        if type(self.student_data) == dict:
            self.department = self.student_data["department"]
            self.level = self.student_data["level"]
            self.name = self.student_data["name"]
        elif self.student_data == None:
            return False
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
        if query == "y" or query == "yes":
            name = input("Input Full name [Surname First] >> ")
            level = int(input("Your Level: "))
            matric = int(input("Your Matric: "))
            department = input("Input Department: ")
            faculty = input("Your faculty: ").lower()
            self.matric = matric
            with open("Data/students.json", "w") as f2:
                if faculty in data:
                    data[faculty][str(level)][matric] ={"name": name, "level": level, "matric": matric, "department": department}
                elif faculty not in data:
                    data[faculty] = {str(level): {matric: {"name": name, "level": level, "matric": matric, "department": department}}}
                json.dump(data, f2, indent=4)
            print("Profile Created !! You can now log in")
            return True
        else:
            return False
        
class Lecturer: 
    def __init__(self, matric):
        self.lecuturer_data = None
        self.name  = None
        self.matric = matric
        self.role = None
        self.questions = questions
        self.course_code = None
    def checkData(self):
        for faculty in lecturers:
            if str(self.matric) in lecturers[faculty]:
                for matric in lecturers[faculty]:
                    if matric == str(self.matric):
                        self.name = lecturers[faculty][matric]["name"]
                        self.lecuturer_data = lecturers[faculty][matric]
                        return True
            else:
                return False

