import random


class School:
    def __init__(self,name,address):
        self.name = name
        self.address = address
        self.teachers = {}
        self.classrooms = {}
        
    def add_classroom(self, classroom):
        self.classrooms[classroom.name] = classroom

    def add_teacher(self, subject, teacher):
        self.teachers[subject] = teacher

    def student_admission(self, student):
        if student.enr_cls in self.classrooms:
            self.classrooms[student.enr_cls].add_student(student)
        else:
            print("Class doesn't exist.")
        
        
        
    @staticmethod
    def calculate_grade(marks):
        if marks >=80:
            return "A+"
        elif marks >=70:
            return "A"
        elif marks >=60:
            return "B"
        elif marks >=50:
            return "C"
        elif marks >=33:
            return "D"
        elif marks < 33:
            return "F"

    @staticmethod
    def grade_to_value(grade):
        if grade == "A+":
            return 5
        elif grade == "A":
            return 4
        elif grade == "B":
            return 3.5
        elif grade == "C":
            return 3
        elif grade == "D":
            return 2
        elif grade == "F":
            return 1


    @staticmethod
    def value_to_grade(value):
        if value >= 5:
            return "A+"
        elif value >=4:
            return "A"
        elif value >= 3.5:
            return "B"
        elif value >= 3:
            return "C"
        elif value >=2:
            return "D"
        elif value < 2:
            return "F"

    def __repr__(self):
        text = f"School Name : {self.name}\nAddress : {self.address}"
        for classroom in self.classrooms.values():
            text += f"\nClassroom : {classroom.name}"
            for student in classroom.students:
                mark_text = " , ".join(f"{k} : {v}" for k,v in student.marks.items())
                text += f"\n\t{student.name} -> {mark_text}"
        return text
                

class ClassRoom:
    def __init__(self,name):
        self.name = name
        self.students = []
        self.subjects = []

    def add_student(self,student):
        self.students.append(student)
        
    def add_subject(self,subject):
        self.subjects.append(subject)
        
    def take_semester_final(self):
        for subject in self.subjects:
               subject.exam(self.students)
               
    def get_top_students(self):
        pass

class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)

    def teach(self):
        pass

    def evaluate_exam(self,max_marks):
        return random.randint(0,max_marks)

class Subject:
    def __init__(self, name, teacher, max_marks, pass_marks):
        self.name = name
        self.teacher = teacher
        self.max_marks = max_marks
        self.pass_marks = pass_marks

    def exam(self, students):
        for student in students:
            student.marks[self.name] = self.teacher.evaluate_exam(self.max_marks)
            student.grades[self.name] = School.calculate_grade(student.marks[self.name])


class Student(Person):
    def __init__(self, name, enr_cls):
        super().__init__(name)
        self.enr_cls = enr_cls
        self.marks = {}
        self.grades = {}
        self.final_grade = None

    def calculate_final_grade(self):
        value = []
        for grade in self.grades.values():
            value.append(School.grade_to_value(grade))
        avg = sum(value)/ len(value)
        self.final_grade = School.value_to_grade(avg)
        
school = School("ABC", "Tabuk")
t = Teacher("Mr. Karim")
math = Subject("Math", t, 100, 33)
english = Subject("English", t, 100, 33)
s1 = Student("Rahim", 8)
s2 = Student("Karim", 8)
eight = ClassRoom("Eight")
school.add_classroom(eight)
eight.add_student(s1)
eight.add_student(s2)
eight.add_subject(math)
eight.add_subject(english)
eight.take_semester_final()
print(s1.marks, s1.grades)
print(s2.marks, s2.grades)

print(school)