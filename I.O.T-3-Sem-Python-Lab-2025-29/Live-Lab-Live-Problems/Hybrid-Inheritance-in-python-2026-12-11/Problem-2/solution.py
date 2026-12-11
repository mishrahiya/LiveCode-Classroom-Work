# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 10:01 AM

# Write your Python solution below
class shape:
    def describe(self,name):
        return f"this is a (name)"

class rectangle(shape):
    def area(self,width,height):
        return width*height

class color:
    def get_color(self,color):
        return color

class coloredrectangle(rectangle,color):
    pass

box=coloredrectangle()  
desc = box.describe("rectangle")
col = box.get_color("blue")
ar = box.area(5,4) 

print(f"(desc),its color is (col),and its area is (ar).")                              