# STUDENT DETAILS
class student:
    def display(self):
        self.student_id = int(input("enter student id: "))
        print("student ID:", self.student_id)
        print("Name: Arun")
        print("Department: B.com")
        print("Year: 2nd year")

# creating object
s1 = student()
# display details
s1.display()
