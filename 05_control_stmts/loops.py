# Looping Structures (Making Repetitions/Iteration Statements)

# while loop 

while False:
    print("Repeat....")
    print("This Code............")
    
# while True: # Always True -> This Forms Infinite Loop 
#     print("Repeat....")
#     print("This Code............")

# Counters 
count = 1
while count <= 5:
    print(f"Count is {count}")
    count += 1

print("=================")

# Generate Employee ID's Start From 10001 to 15000
emp_id = 10001
while emp_id <= 15000:
    print(f"Employee ID Generated {emp_id}")
    emp_id += 1 
    
print("=================")

# use while loop, when we don't know number of Iterations/Repetitions in advance

# You Found a Lost Phone, Trying To Break Password / PIN
# Tell me at which attempt, the phone will be unlocked ?

actual_pin = "2345"
user_given_pin = ""

while user_given_pin != actual_pin:
    user_given_pin = input("Enter PIN To Unlock: ")
print("Phone Unlocked")    

# For Loop 
prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000]

# Requirement: Some Offer is running -> Provide a discount of 250 on each product 
# In lists we have index, which starts from zero and keeps incrementing

print("================= Prices Before Discount =================")
print(prices_products)
# print(prices_products[index]) # Syntax 
print(prices_products[0])
print(prices_products[1])
# .
# .
# .


print("================= Prices After Discount =================")
print(prices_products[0] - 250)
print(prices_products[1]- 250 )

print("=================")

# prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000,....,100000]

prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000,100000]

print("================= Prices Before Discount =================")
for variable_name in prices_products:
    print(variable_name)

print("================= Prices After Discount =================")
for variable_name in prices_products:
    print(variable_name - 250)

print("=================")   

for number in range(0, 11, 1):
    print(number)
    
for emp_id in range(10001,15001,1):
    print(f"Employee ID Generated {emp_id}")
    
# prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000,....,100000]

for price_product in range(1000,100500,500):
    print(f"Price Of Product {price_product}")
    
for number in range(1, 11, 1):
    print(number)
    
for number in range(10, 1, -1):
    print(number)