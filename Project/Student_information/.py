class Subjects() : 
    def __init__(self , code , name , credit , score ) : 
        self.code = code 
        self.name = name 
        self.credit = credit 
        self.score = score 
    def show(self) : 
        print("Subject code : ", self.code) 
        print("Subject name : ", self.name) 
        print("The number of credit : ", self.credit)
        print("Subject score : ", self.score)
class infor_student() : 
    def __init__(self, ID, name , subjects) : 
        self.ID = ID
        self.name = name 
        self.subjects = subjects
    def show2(self) : 
        print("Student ID : ", self.ID)
        print("Student name : ", self.name)
        print("Subjects".upper()) 
        for i in self.subjects: 
            i.show()
    def average_score(self) : 
        if not self.subjects : 
            return 0
        total = sum(i.score for i in self.subjects)
        return total / len(self.subjects)
    def statistical(self) : 
        passed = sum(1 for i in self.subjects if i.score >= 5)
        failed = sum(1 for i in self.subjects if i.score < 5)
        return passed , failed 
students = []
def input_subject() :
    code = input("Subject code : ")
    name = input("Subject name : ")
    credit = int(input("The number of credit : "))
    score = float(input("Subject score : "))
    return Subjects(code , name , credit , score)####
    
def input_student1() : 
    ID = input("Student ID : ")
    name = input("Student name : ")
    n = int(input("Enter the number of subjects student : "))
    subjects = []
    for i in range(n) : 
        subject = input_subject()
        subjects.append(subject)
    return infor_student(ID, name , subjects)
def input_student2() : 
    n = int(input("Enter the number of studens : "))
    for i in range(n) : 
        student = input_student1()
        students.append(student)
def output_student() : 
    for index , i in enumerate(students, start = 1) :
        print("_" * 50)
        print(f"Student {index} !".upper())
        i.show2()
def search_through_ID(id) :
    for i in students : 
        if i.ID == id : 
            print("Student in this class!")
            return
    print("Student not in this class!")
def add_student() : 
    temp = input_student1() 
    students.append(temp)
    print("Complete adding students to the list!".upper())
def delete_student(name1) :
    for i in students : 
        if i.name == name1 : 
            students.remove(i)  
            print("Complete deleting students to the list!".upper())
            return 
    print("Student name doesn't exist in this list!".upper())
def highest_average_score() : 
    if not students : 
        return 0
    highest = max(students , key=lambda a : a.average_score())
    print(f"{highest.name} has highest average score with : {highest.average_score():.2f}")
def sort_students(descending=False) : 
    sort = sorted(students , key=lambda a : a.average_score() , reverse=descending)
    for i in sort : 
        print(f"Name : {i.name} \t Average_score : {i.average_score():.2f}")
def performance1(i) : ##
    score = i.average_score()
    if score >= 9 : 
        return "Excellent!"
    if score >= 8 : 
        return "Good!"
    if score >= 7 : 
        return "Pretty Good!"
    if score >= 6 : 
        return "Average!"
    if score >= 5 : 
        return "Bad!"
    else :
        return "Too Bad!"
def performance2() : 
    for i in students : 
        category = performance1(i)
        print(f"Name : {i.name} \t Category : {category} \t Average score : {i.average_score():.2f}")
def statistical_probability() : 
    sum_passed = 0 
    sum_failed = 0
    for i in students : 
        passed1 , failed1 = i.statistical()
        sum_passed += passed1
        sum_failed += failed1
    print(f"The number of subjects student passed : {sum_passed}")
    print(f"The number of subjects student failed : {sum_failed}")
input_student2() 
output_student()
id = input("Enter ID you want to find : ")
search_through_ID(id)
name1 = input("Enter name student you want to delete : ")
delete_student(name1)
highest_average_score()
print("Sort the students list ascending by average score!".upper())
sort_students(descending=False)
performance2()
statistical_probability()