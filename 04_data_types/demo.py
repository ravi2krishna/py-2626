# Data Types 

# Numeric Types 

data = 10 
print(type(data))

data = 10.5 
print(type(data))

# a + ib (complex number)
# data = 3 + i5 
# In Python a + bj (complex number)
data = 3 + 5j
print(type(data))

data = True 
print(type(data))

data = None 
print(type(data))

data = "hello" 
print(type(data))

# List
data = [10,20,30,40,50]
print(type(data))

# Tuple
data = (10,20,30,40,50)
print(type(data))

# Set
data = {10,20,30,40,50}
print(type(data))

# Dictionary
data = {"name":"Ravi","course":"python","duration":90}

# Custom Data Type
# Requirement From Some Training Institute, They Want To Store Students Data 
class Student:
    student_id = 101     
    student_name = "Ravi"
    student_email = "ravi2krishna@gmail.com"
    student_contact = 9900990099
    student_gpa = 9.2 
    student_enrolled_courses = ["python","sql","ai"]
    student_enrolled_courses_prices = (10000,10000,25000)
    
data = Student()
print(type(data))

# Type Conversion / Implicit Conversion [Automatic]
n1 = 10 # int 
n2 = 5.5 # float 
sum = n1 + n2 # float 
print(sum) 
print(type(sum))

# Type Casting / Explicit Conversion [Manual]
price = 1120.50
print(type(price))
print(price)
round_off_price = int(price)
print(type(round_off_price))
print(round_off_price)
