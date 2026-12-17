# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Create a Student class with a private variable __marks)
# Score: Submitted (Evaluation Completed)
# Synced: Thursday, December 17, 2026 at 10:02 AM

# Write your Python solution below
class student:
    def __init__(self,marks):
        self.__marks = marks

    def get_marks (self):
        return self.__marks    

    def set_marks(self,marks):
        if 0 <= marks <=100:
            self.__marks= marks
        else:
            print("invalid")
    
s1 =student(90)

print("current marks")
s1.get_marks()

s1.set_marks(99)
print("update marks")
print (s1.get_marks())

s1.set_marks(70)
print("current marks")
print (s1.get_marks())


