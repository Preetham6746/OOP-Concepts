class Student:
    School="ABC School"
    
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        
    def display(self):
        print("Name:",self.name)
        print("Marks:",self.marks)
        print("School:",Student.School)
        
    def is_pass(self):
        if self.marks>=40:
            return "PASS"
        else:
            return "FAIL"
            
    def grade(self):
        if self.marks>=90:
            return "Grade A"
        elif self.marks>=75:
            return "Grade B"
        elif self.marks>=50:
            return "Grade C"
        else:
            return "Grade D"
            
    def update_marks(self,marks):
        self.marks=marks
        
            
s1=Student("Preetham",70)
s2=Student("Ali",25)
s3=Student("Vivek",98)
s4=Student("Ganesh",86)

s1.update_marks(99)

Student.School="Mother Teresa"

s1.display()
print("Result:",s1.is_pass(),s1.grade())

s2.display()
print("Result:",s2.is_pass(),s2.grade())

s3.display()
print("Result:",s3.is_pass(),s3.grade())

s4.display()
print("Result:",s4.is_pass(),s4.grade())




