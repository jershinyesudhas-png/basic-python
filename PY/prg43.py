# class person:
#     def __init__(self, fname, lname):
#         self.fname = fname
#         self.lname = lname
#     def display(self):
#         print(f"Name: {self.fname}, Father's Name: {self.lname}")
# class student(person):
#     def __init__(self, fname, lname,year):
#        person.__init__(self, fname, lname)
#        self.year = year 
#     def display(self):
#         print(f"completed on :{self.year}")
#         print(f"Name: {self.fname}, Father's Name: {self.lname}, Year: {self.year}")
# s1=student("arun", "kumar", 2026)
# s1.display()

class person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
    def display(self):
        print(f"Name: {self.fname}, Father's Name: {self.lname}")
class student(person):
    def __init__(self, fname, lname,year):
       person.__init__(self, fname, lname)
       self.year = year 
    def display(self):
        print(f"completed on :{self.year}")
        print(f"Name: {self.fname}, Father's Name: {self.lname}, Year: {self.year}")
s1=student("arun", "kumar", 2026)
s1.display()
p1=person("raj", "sharma",)
p1.display()