# String Operations / Methods 

# Manipulations
greet = 'hi'
print(greet)
print(type(greet))

result = greet.capitalize()
print(type(result))
print(result)

print(greet)

# Transformation 
# RAvI2KRishNA --> ravi2krishna@gmail.com

email = input("Enter Your Email ID: ")
print("Original Email: "+email)

# lower() string method to convert a string to lowercase in Python
transformed_email = email.lower()
print("Transformed Email: "+transformed_email)

transformed_email = transformed_email + "@gmail.com"
print("Transformed Email: "+transformed_email)

# Validations
pan = input("Enter Your PAN ID: ")
print("Original PAN: "+pan) # @bnzpm2501F ---- pm2501 ---- bnzpm12345 - bnzpm2501f ---> BNZPM2501F 

# isalnum() method to check if a string contains only letters and numbers
valid_pan = pan.isalnum() and len(pan) == 10
print(f"Given PAN {pan} is {valid_pan}")

first_five = pan[0:5:1] # only alphabet
next_four = pan[5:9:1] # only number
last_one = pan[-1] # only alphabet

# isalpha(): check consists purely of alphabetic characters, use this 
# isdigit(): check consists purely of numeric characters, use this 
if len(pan) == 10:
    if first_five.isalpha() and next_four.isdigit() and last_one.isalpha():
        print("Transformed PAN: "+pan.upper())
    else:
        print(f"Given PAN {pan} is Invalid")
else:
    print(f"Given PAN {pan} is Invalid, Should Be 10 Character")