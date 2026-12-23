# Conditional Structures (Making Decisions)

# if
if False: # Code is not analyzed because condition is statically evaluated as false
    print("Let's See If It Executes")
    
if True: 
    print("This Will Execute")
     
if 5 > 2: 
    print("Yes 5 > 2 Is Correct")

if 5 < 2: 
    print("Yes 5 < 2 Is Correct")
    
num = -10
if num > 0:
    print("Positive Number")
if num < 0:
    print("Negative Number")
    
# if else 
num = -10
if num > 0:
    print("Positive Number")
else:
    print("Negative Number")
    
# input() function
name = input("Enter Your Name: ")
print("Hello "+name)

num = input("Enter Number: ")
num = int(num)
if num > 0: # TypeError: '>' not supported between instances of 'str' and 'int'
    print("Positive Number")
else:
    print("Negative Number")
    
# Interpolation
num = int(input("Enter Number: "))
if num > 0: 
    print(f"Given Number {num} Is Positive Number ")
else:
    print(f"Given Number {num} Is Negative Number")
    
# Voting App 
name = input("Enter Your Name: ")
age = int(input("Enter Your Age: "))

if age >= 18:
    print(f"{name} You Can Vote")
else:
    print(f"{name} You Cannot Vote")

# Conditional Expression     
# value_if_true if condition else value_if_false 
age = int(input("Enter Your Age Again: "))
print("You Can Vote" if age >= 18 else "You Cannot Vote")

# elif ladder 
# Say We Want To Check Student Passed Or Failed 
marks = int(input("Enter Your Marks: "))
if marks >= 35:
    print("Passed")
else:
    print("Failed")


# Say We Want To Check Student Grade
# 90 and above - A Grade
# 75 and above but below 90 - B Grade
# 60 and above but below 75 - C Grade
# 60 and above but below 50 - D Grade
# 35 and above but below 50 - E Grade
# Below 35 Failed 

marks = int(input("Enter Your Marks: "))
if marks >= 90:
    print("A Grade")
elif marks >= 75:
    print("B Grade")
elif marks >= 60:
    print("C Grade")
elif marks >= 50:
    print("D Grade")
elif marks >= 35:
    print("E Grade")
else:
    print("Failed")
    
# match case 
role = input("Enter Your Role: ")
match role:
    case "student": # student =! Student 
        print("Student Has Read Only Access To Document")
    case "trainer":
        print("Trainer Has Read & Write Only Access To Document")
    case "admin":
        print("Administrator Has Read, Write and Delete Access To Document")
    case _:
        print("OOPS!!!! Unknown User Role")
    


choice = int(input("Enter Your Choice: "))

match choice:
    case 1: 
        print("Biryani Ordered")
    case 2:
        print("Dosa Ordered")
    case 3:
        print("Pizza Ordered")
    case _:
        print("We Have Only Three Items")