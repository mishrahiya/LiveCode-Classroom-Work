# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Smart Device Hierarchy (Multilevel + Multiple))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 10:02 AM

# Write your Python solution below
class device:
    def power_on(self):
        print("device is on")

class phone(device):
    def call(self):
        print("making a call")

class fitnesstracker:
    def track_steps(self):
        print("counting steps")

class smartwatch(phone,fitnesstracker):
    def show_time(self):
        print("showing time")

sw=smartwatch()
sw.power_on()
sw.call()
sw.track_steps()
sw.show_time()
                
