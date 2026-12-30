# Strings 

# Single Line Strings: Use '' or " "
s1 = 'hello' # Recommended
print(s1)
print(type(s1))

s1 = "hello" # Recommended
print(s1)
print(type(s1))

s1 = """hello""" # Not Recommended
print(s1)
print(type(s1))

s1 = '''hello''' # Not Recommended
print(s1)
print(type(s1))

# Multi Line Strings: Use """ """ or ''' ''' 
# define_python = 'Python is a high-level, general-purpose programming language 
#         that emphasizes code readability, simplicity, and ease-of-writing 
#         with the use of significant indentation, 
#         an extensive ("batteries-included") standard library, and garbage collection. '

define_python = '''Python is a high-level, general-purpose programming language 
that emphasizes code readability, simplicity, and ease-of-writing 
with the use of significant indentation, 
an extensive ("batteries-included") standard library, and garbage collection. '''

print(define_python)
print(type(define_python))

define_python = """Python is a high-level, general-purpose programming language 
that emphasizes code readability, simplicity, and ease-of-writing 
with the use of significant indentation, 
an extensive ("batteries-included") standard library, and garbage collection. """

print(define_python)
print(type(define_python))

# you use single quote in a string, enclose them in double quotes 
question = "hwo are you?"
# answer = 'i'm fine' # i'm fine 
answer = "i'm fine"
print(answer)

# you use double quote in a string, enclose them in single quotes 
question = "hwo are you?"
# answer = "i"m fine"
answer = 'i"m fine'
print(answer)

# you use both single quote and double quote in a string, enclose them in triple single / double quotes 
question = "hwo are you?"
# answer = 'i"m fine i'm fine'
answer = '''i"m fine i'm fine'''
print(answer)
answer = """i"m fine i'm fine"""
print(answer)

# Indexing
text = "python"
# print(text[index])
print(text[0])
print(text[2])

print(text[-1])
print(text[-2])

# print(text[12]) # IndexError: string index out of range

text = "python"
print(text[0])
print(text[1])
print(text[2])
print(text[3])
print(text[4])
print(text[5])

print("======")

text = "python is programming language"
for character in text:
    print(character)

print("======")

# Slicing

text = "python"
# print(text[start:end:step])
print(text[0:3:1]) # pyt

print(len(text))
            # 0   1 2  3  4  5
            # p   y t  h  o  n
            # -6 -5 -4 -3 -2 -1    
print(text[::]) # print(text[0:6:1])
print(text[0:6:1]) # python
print(text[0:6:2]) # pto
print(text[-4:-1:1]) # tho
print(text[-4:-1:-1]) # empty
print(text[-4:-6:-1]) #  ty

# String Concatenation
s1 = "good "
s2 = "morning"
print(s1+s2)

# Formatted String Literals (f-strings)
age = 30
# print("My Age Is "+age) # TypeError: can only concatenate str (not "int") to str
print("My Age Is {age}")
print(f"My Age Is {age}")

# String Repetition 
laugh = "Haha"
print(laugh)

hard_laugh = laugh * 5
print(hard_laugh)

# String Immutability 
greet = "hi"
print(greet)

# Goal Is Hi
print(greet[0]) # h
# greet[0] = 'H' # TypeError: 'str' object does not support item assignment
# print(greet[0]) # H

greet = ['h','i']
print(greet)
print(greet[0]) # h
greet[0] = 'H' 
print(greet[0]) # H # Lists are Mutable 