# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Temperature Converter)
# Score: 0.6/1 (3/5 Test Cases Passed)
# Synced: Thursday, December 17, 2026 at 10:12 AM

# Write your Python solution below
class thermometer:
    def __init__(self,celsius):
        self.__celsius = __celsius

    def set_temp(self,temp):
        if temp >= -273.15:
            self.__celsius = temp
        else:
            print("invalis")

    def get_fahrenheit(self):
        return(self.__celsius*9/5+32) 

t1= thermometer(25)

print("twmp in celsius",25)
print ("temp in fahrenheit")
print(t1.get_fahrenheit())

