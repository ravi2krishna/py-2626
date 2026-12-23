# Nested Conditionals 

# inner condition is only checked if the outer condition is true. 
if False:
    print("Outer Condition")
    if True:
        print("Inner  Condition")

if True:
    print("Outer Condition")
    if True:
        print("Inner  Condition")
        
if True:
    print("Outer Condition")
    if False:
        print("Inner  Condition")
        
# Voting App With ID Verification
age = int(input('Enter Your Age: '))
if age >= 18:
    has_id = input("Do You have ID (yes/no): ")
    if has_id == "yes":
        print("You Can Vote")
    else:
        print("You Cannot Vote Without ID Proof")
else:
    print("You Cannot Vote With Under Age")