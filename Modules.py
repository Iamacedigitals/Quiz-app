import json
# from data import students as data

with open("Data/students.json", "r") as f:
    data = json.load(f)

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
        if query == "y":
            name = input("Input Full name [Surname First] >> ")
            level = int(input("Your Level: "))
            matric = int(input("Your Matric: "))
            department = input("Input Department: ")
            faculty = input("Your faculty: ").lower()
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
    def startTest():
        test_query = input("Would you like to start the test: Y->Yes/N->No  ").lower()
        if test_query == "y":
            print("Test started")

