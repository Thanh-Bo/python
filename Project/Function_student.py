class Subject() : 
    def __init__(self, code,  name_subject , credit , score) : 
        self.code = code 
        self.name_subject = name_subject 
        self.credit = credit
        self.score = score 
    def show_infor2(self) : 
        print("Subject code : ", self.code) 
        print("Subject name : ", self.name_subject) 
        print("Credits : ", self.credit) 
        print("Score : ", self.score) 
class Student() : 
    def __init__(self , ID , name , subjects ) : 
        self.ID = ID
        self.name = name 
        self.subjects = subjects
    def show_infor(self) : 
        print("Student ID : ", self.ID) 
        print("Student name : ", self.name) 
        print("Subjects".upper()) 
        for i in self.subjects : 
            i.show_infor2()
    def average_score(self) : 
        if not self.subjects : 
            return 0 
        total_score = sum(i.score for i in self.subjects)
        return total_score / len(self.subjects)
    def statistical(self) : 
        pass_count = sum(1 for i in self.subjects if i.score >= 5)
        fail_count = sum(1 for i in self.subjects if i.score < 5)
        return pass_count , fail_count
students = []

def input_subjects() : 
    code = input("Subject code : ")
    name = input("Subject name : ")
    credit = int(input("Credit : "))
    score = float(input("Score : "))
    return Subject(code , name , credit , score)############
def input_student() : 
    ID = input("Student ID: ")
    name = input("Student name : ")
    num_subjects = int(input("Enter the number of subjects : "))
    subjects = []
    for i in range(num_subjects) : 
        subject = input_subjects()
        subjects.append(subject)
    return Student(ID , name , subjects)
def input_students() : 
    n = int(input("Enter the number of students : "))
    for i in range(n) : 
        student = input_student()
        students.append(student)

def output_students() : 
    for i in students : 
        print("_" * 40)
        i.show_infor()
def sort(decending=False) : 
    sort_students = sorted(students , key=lambda i : i.average_score(), reverse=decending)
    for i in sort_students : 
        print(f"Student name : {i.name} \t Average score : {i.average_score():.2f}")
def search_code(look_code) : 
    for i in students : 
        if look_code == i.ID: 
            i.show_infor()
            return 
    print("Student not found!")
def add_student() : 
    print("Enter information of student!".upper())
    new_students = input_student()
    students.append(new_students)
def delete_student(name_wanna_delete) : 
    for i in students : 
        if i.name == name_wanna_delete : 
            students.remove(i)
            return 
    print("The name you wanna delete is not in this list".upper())
def academic_performance(i) : 
        score = i.average_score()
        if score >= 9 : 
            return "Excellent" 
        elif score >= 7.5 : 
            return "Good" 
        elif score >= 6 : 
            return "Average" 
        elif score >= 4.5 : 
            return "Bad"
        else :
            return "Too Bad"
def show_academic_performance() : 
    for i in students : 
        print("_" * 40) 
        category = academic_performance(i) 
        print(f"Category : {category}\t Average score : {i.average_score():.2f}")
def statistical_probability() : 
    total_passed = 0
    total_failed = 0 
    for i in students : 
        passed , failed = i.statistical() 
        total_passed += passed
        total_failed += failed  
        print(f"Average score : {i.average_score():.2f}")
        print(f"Subjects passed : {passed} \t Subjects failed : {failed}") 

    print(f"Total subjects passed : {total_passed}")
    print(f"Total subjects failed : {total_failed}")
input_students() 
# show_academic_performance()
# print("Student sorted by ascending average score : ")
# sort(decending=False)
# code_wanna_search = input("Enter code you want to search : ")
# search_code(code_wanna_search) 
# name_wanna_delete = input("Enter name you wanna delete : ")
# delete_student(name_wanna_delete)
# output_students()
# add_student()
# output_students()
statistical_probability()
