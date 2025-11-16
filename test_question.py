import json
import numpy as np

with open("Data/test_questions.json", "r") as f:
    questions = json.load(f)

class Test:
    def __init__(self):
        self.questions = None, # The mother Dictionary
        self.course = None,
        self.answers = None

    def askQuestion(coursecode, self):
        self.questions = questions
        for department in self.questions:
            for course in self.questions[department]:
                if coursecode in self.questions[department]:
                    if coursecode == course:
                        self.course =self.questions[department][course]
                        self.answers = self.course["correct_answers"]
                        for index,question in enumerate(self.course["questions"]):
                            print(f'{question}')    
                            answers = input(f"{self.course["display_options"][str(index)]}: \n Your Answer >>> ").upper()
                            if answers != "" or answers != "s":
                                self.course["chosen_answers"].append(answers)
                                print(self.course["chosen_answers"])
                            elif answers == "" or answers == "s":
                                self.course["chosen_answers"].append(answers)
                                print(self.course["chosen_answers"])
                    return True
                else:
                    print("Invalid Course Try again")
                    return False

    def startTest(self):
        started = True
        while started == True:
            test_query = input("Would you like to start the test: Y->Yes/N->No  ").lower()
            question_status = False 
            if test_query == "y" or test_query == "yes":
                while question_status == False:
                    course_code = input("Input the course code: ")
                    questions = Test.askQuestion(course_code,self)
                    if questions == False:
                        question_status = False
                    elif questions == True: question_status = True
                print("Thanks for using the app")
                started = False
            elif test_query == "n" or test_query == "no":
                print("Thanks for using the app")
                started = False
            else:
                print("Invalid input, Try again!! ")
        print("Test Ended")


    def checkOptions(self):
        manuscript = np.array(self.answers)
        chosen_answers = np.array(self.course["chosen_answers"])
        score = 0
        for eachOption in chosen_answers == manuscript:
            if eachOption == True:
                score +=1
            elif eachOption == False:
                continue
        print(score)
        return score


newTest = Test()
newTest.startTest()
newTest.checkOptions()
