# Branching Structures / Statements (Jump Statements)

for num in range(1,11,1):
    print(num)
    
print("============")

# break: helps you exit/stop the loops  
for num in range(1,11,1):
    # stop when num is 5
    if num == 5: # we have 20k employees, find emp, found at 12500, so stop there
        break
    print(num)

print("============")
    
# continue: helps you skip the current iteration 
for num in range(1,11,1):
    # skip the 5th iteration
    if num == 5: # we have 20k employees, skip bonus for emp 12500
        continue
    print(num)
    
print("============")

# pass: acts as a placeholder, does nothing 
# Requirement - To Perform Some Operations in the Future 
# When Salary is above 25000, we want to do something in the Future 
# emp_salary = 15000

emp_salary = 15000
if emp_salary > 25000:
    pass # _______ # will decide in future

# Other Operations To Work On 
print("Working With Next Functionalities")

# When working with OOP 
# Student User
class Student:
    student_id = 101
    student_name = "Ravi"
    
# Trainer User 
class Trainer:
    pass 

# Trainer Admin 
class Trainer:
    admin_id = 909
    admin_email = "admin@ibm.com" 
    