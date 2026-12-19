class Student():
    def __init__(self,age,name,height,city):
        self.age=age
        self.name=name
        self.height=height
        self.city=city
    def print_details(self):
        print (f"The Student name is {self.name}")
    def change_details(self):
        user=input("Do you want to change your: Age, Name, Height or City?")
        if user=='Age':
            self.age=input("What age do you want to change it to?")
        elif user=='Name':
            self.name=input("What name do you want to change it to?")
        elif user=='Height':
            self.height=input("What height do you want to change it to?")
        else:
            self.city=input("What city do you want to change it to?")
    
s1=Student(14,"Asmee",155,"Amsterdam")
print(s1.name)
s1.print_details()