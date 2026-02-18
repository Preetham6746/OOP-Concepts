class Employee:
    company="capgemini"
    
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        
    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Company:",Employee.company)
    
    def bonus(self):
        return self.salary*0.10
    
    def salary_increment(self,amount):
        self.salary+=amount
        
    def compare_salary(self,other):
        if self.salary>other.salary:
            print(self.name,"earns more than",other.name)
        elif self.salary<other.salary:
            print(other.name,"earns more than",self.name)
        else:
            print(self.name,"and",other.name,"earns equall salary")
        
e1=Employee("preetham",45000)
e2=Employee("Suresh",30000)


e1.salary_increment(2000)
e1.display()

e1.compare_salary(e2)


