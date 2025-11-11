# Task1. Write Python code to calculate:
# a. 15 divided by 4
# b. The remainder when 17 is divided by 3
# c. 5^3

num1 = 15
num2 = 4
print(num1 / num2)

digit1 = 17
digit2 = 3
print(digit1 % digit2)

c = 5
print(c ** 3)

# Task2. Look at the values below and identify their type (use lines of code to show you each type):
# a. 42
# b. 3.14159
# c. “Hello World”

a = 42
b = 3.14159
c = "Hello World"

print(type(a))
print(type(b))
print(type(c))

# 3. Combine first and last names using different concatenation methods

first_name = "Aitbubu"
last_name = "Abdyibraeva"

# 1️⃣ Using + operator
print(first_name + ' ' + last_name)

# 2️⃣ Using f-string (modern and preferred)
print(f'{first_name} {last_name}')

# 3️⃣ Using str.format() method
print('{} {}'.format(first_name, last_name))

# 4️⃣ Using C-style formatting (%)
print('%s %s' % (first_name, last_name))


# 4. Write a program that:
# a. Stores your age in a variable.
# b. Stores the current year in another variable.
# c. Calculates what year you will turn 100.
# d. Prints the result.

age = 32
current_year = 2025

year_turn_100 = current_year + (100 - age)

print("You will turn 100 years old in the year:", year_turn_100)


# 5. Ask the user for their favourite colour.
# 6. Print how many letters are in that colour word.

fav_color = input("Enter your favorite color: ")  # asks user
print(fav_color)                                 # prints the color
print(len(fav_color))                            # prints number of letters

# 7. The variable height = “2.453” is a string. Convert it to a float and
# multiply it by 2 and print the result.
height = "2.453"
# multiply = float(height)
# print(multiply * 2)

multiply = float(height) * 2
print(multiply)


# 8. Boolean logic practice

is_monday = True
is_sunny = False

print(is_monday and is_sunny)   # False  → both must be True for AND to be True
print(is_monday or is_sunny)    # True   → only one needs to be True for OR
print(not is_sunny)             # True   → NOT reverses the value (False → True)


# 9. Compare two numbers

x, y = 12, 8

print(x > y)      # True  → 12 is greater than 8
print(x == y)     # False → 12 is not equal to 8
print(x <= 25)    # True  → 12 is less than or equal to 25


# 10. Write the code that asks the user for their name and age and prints it as
# follows (where Jack is the name inputted and age is the age inputted):
# Hello Jack, you are 21 years old.
# a. Print whether their age is older than 18.

name = input("What is your name?: ")
age = int(input("What is your age?: "))

# Print greeting
print(f"Hello {name}, you are {age} years old.")

# Check if older than 18
if age > 18:
    print("You are older than 18.")
elif age == 18:
    print("You are exactly 18 years old.")
else:
    print("You are less than 18.")


# 11. Write the code using ONE print() to produce the following:
# Humpty Dumpty sat on a wall
# Humpty Dumpty had a GREAT fall
# All the kings horses and all the kings men
# Couldn’t put Humpty together again!!!

print("""Humpty Dumpty sat on a wall
Humpty Dumpty had a GREAT fall
All the kings horses and all the kings men
Couldn’t put Humpty together again!!!""")


# 12. Using the print() write the code that asks for the user’s first
# name, like John, and prints it out in a single line, twice, so that
# there is an exclamation mark at the beginning, in between the name, and
# at the end, like this:
# !John!John!

# 12. Using the print() write the code that asks for the user’s first
# name, like John, and prints it out in a single line, twice, so that
# there is an exclamation mark at the beginning, in between the name, and
# at the end, like this:
# !John!John!

name = input("What is your name?: ")
print(f"!{name}!{name}!")

# 13. Fix this code so that the whole calculation, complete with the
# result is printed on a single line. Do not change the number of print
# commands.
# print(10)
# print(“ + “)
# print(8)
# print(“ – “)
# print(5)
# print(“ = “)
# print( 10 + 8 – 5)

print(10, end="")
print(" + ", end="")
print(8, end="")
print(" - ", end="")
print(5, end="")
print(" = ", end="")
print(10 + 8 - 5)


# 14. Calculate BMI

weight = 70    # kg
height = 1.75  # meters

bmi = weight / (height ** 2)  # BMI formula

# 1️⃣ Using f-string
print(f"BMI: {bmi:.2f}")

# 2️⃣ Using format()
print("BMI: {:.2f}".format(bmi))

# 3️⃣ Using round() inside print()
print("BMI:", round(bmi, 2))

# 4️⃣ Concatenation (must convert to string)
print("BMI: " + str(round(bmi, 2)))


# 15. Jobseeker profile

name = "Henry Jones"
age = 20
skills = {
    "python": "beginner",
    "java": "veteran",
    "programming": "semiprofessional"
}
salary_range = "2000-3000"

# Print profile
print(f"My name is {name}, I am {age} years old")
print("My skills are")
for skill, level in skills.items():
    print(f"- {skill} ({level})")
print(f"I am looking for a job with a salary of {salary_range} pounds per month")


