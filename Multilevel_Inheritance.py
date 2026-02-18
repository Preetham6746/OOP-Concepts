class GrandFather():
    def house(self):
        print("own house")
class Parent(GrandFather):
    def car(self):
        print("own car")
        
class child(Parent):
    def bike(self):
        print("bike")

c=child()
c.house()
c.car()
c.bike()