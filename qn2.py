# Create a class Student with attributes name and marks. Create three objects
# of the class and display their details using a method show_details().


class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def showdetails(self):
        print("Name:",self.name)
        print("Marks:",self.marks)

s1=Student("Shishir Poudel",[100,99,78])
s2=Student("Ramesh Thapa",[90,80,70])
s3=Student("Ram Hari Pandey",[99,80,79])
s1.showdetails()
s2.showdetails()
s3.showdetails()