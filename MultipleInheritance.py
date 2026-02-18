class Father:
    def skills(self):
        print("driving")
class Mother:
    def talent(self):
        print("cooking")
        
class child(Father,Mother):
    pass

c=child()
c.skills()
c.talent()