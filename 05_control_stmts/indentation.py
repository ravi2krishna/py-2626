# Indentation Rules 

# -> When to use Space ? -> When we write block of code (:)
# -> When Not to use Space ? -> Single Line Statement 
# -> How many spaces to use ? -> At least one, but recommended is 4 (tab)

print("Hello") # No use Of Space
# print("Hi") # No use Of Space # Unexpected indentation

# class Student:
# student_name = "Ravi" # Expected indented block

# At least one space 
class Student:
 student_name = "Ravi"
 
# two spaces
class Student:
  student_name = "Ravi"
  
# ten spaces
class Student:
          student_name = "Ravi"
          
# Best Practice is use 4 spaces 
class Student:
    student_name = "Ravi"

# # "Consistent Number Of Spaces"  
# class Student:
#   student_name = "Ravi"
#  student_email = "Ravi" # Unindent amount does not match previous indent

# "Consistent Number Of Spaces"  
class Student:
  student_name = "Ravi"
  student_email = "Ravi"