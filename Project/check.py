class infor_students() : 
    def __init__(self , stt, ID , name , essay , final_exam) : 
        self.stt = stt 
        self.ID = ID 
        self.name = name 
        self.essay = essay 
        self.final_exam = final_exam
    def show(self) : 
        print("Numerical order of the student : ", self.stt) 
        print("Student ID : ", self.ID) 
        print("Student name : ", self.name )
        print("Essay score : ", self.essay)
        print("Final exam score : ", self.final_exam)
    def final_score (self) : 
        return round((0.3 * self.essay) + (0.7 * self.final_exam) , 2)
    def convert_GPA(self) : 
        return round((self.final_score() / 10 ) * 4 , 2)
students = []
def input_students() :
    n = int(input("Enter the number of the students : "))
    for i in range(n) :  
        stt = input("Numerical order of the student : ")
        ID = input("Student ID : ")
        name = input("Student name : ")
        essay = float(input("Essay score : "))
        final_exam = float(input("Final exam score : "))
        student = infor_students(stt , ID , name , essay , final_exam) 
        students.append(student)

def output_students() : 
    for i in students : 
        print("_" * 50)
        i.show()
        print(f"Final score : {i.final_score():.2f}")
        print(f"GPA : {i.convert_GPA()}")
def sort_student(descending=False) : 
    sort = sorted(students , key=lambda i : i.final_score(), reverse=descending)
    print("Sort student list ascending by final score!".upper())
    for i in sort : 
        print(f"Name : {i.name} \t Final score : {i.final_score():.2f}")
def pass_or_not() : 
    passed = 0 
    failed = 0 
    for i in students : 
        if i.final_score() >= 5 : 
            passed += 1
        else : 
            failed += 1
    print(f"The number of the students who PASSED : {passed}")
    print(f"The number of the students who FAILED : {failed}")
def highest_lowest() : 
    highest = max(students , key=lambda i : i.final_score())
    lowest = min(students , key=lambda i  : i.final_score())
    print(f"{highest.name} is the highest final score!")
    print(f"{lowest.name} is the lowest final score!")
def all_average_score () : 
    total = 0 
    for i in students : 
        total += i.final_score()
    return round(total / len(students), 2) if students else 0
input_students()
output_students()
sort_student(descending=False)
pass_or_not()
print(f"Average final score: {all_average_score()}")