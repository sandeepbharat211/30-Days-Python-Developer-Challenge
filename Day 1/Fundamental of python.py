# Exercise 1 – Personal information
# User se name, age, city aur qualification input lo aur print karo.
# username = input("Enter your username: ")
# age = int(input("Enter your age: "))
# city = input("Enter your city name: ")
# qualification = input("Enter your qualification: ")
# print("*"*30)
# print("Welcome " + username)
# print("Your age is: ",age)
# print("Your city is: " + city)
# print("Your qualification is: " + qualification)
# print("*"*30)

###########################################################################
# Exercise 2 – Calculator
# Do numbers input lo aur addition, subtraction, multiplication, division perform karo.
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# print("\nChoose an operation:")
# print("1. Addition")
# print("2. Subtraction")
# print("3. Multiplication")
# print("4. Division")
# operation = input("Enter the operation (1-4 or operation name): ").strip().lower()
# match operation:
#     case "1" | "addition":
#         print(f"{num1} + {num2} = {num1 + num2}")
#
#     case "2" | "subtraction":
#         print(f"{num1} - {num2} = {num1 - num2}")
#
#     case "3" | "multiplication":
#         print(f"{num1} * {num2} = {num1 * num2}")
#
#     case "4" | "division":
#         if num2 != 0:
#             print(f"{num1} / {num2} = {num1 / num2}")
#         else:
#             print("Error: Division by zero is not allowed.")
#
#     case _:
#         print("Please enter a valid operation.")

###########################################################################

# Exercise 3 – Data types
# Ek int, float, string, boolean, list aur dictionary variable banao aur unka type print karo.

# num = 210102003
# name = "Sandeep"
# is_developer = True
# marks = [50,80,89,94]
# employee_info = {'Name' : "Sandeep", 'Age' : 23, 'city': "Seoni"}
# print(num,type(num))
# print(name,type(name))
# print(is_developer,type(is_developer))
# print(marks,type(marks))
# print(employee_info,type(employee_info))

###########################################################################

# Exercise 4 – Swap two numbers
# Do variables ki values swap karo.

# num1=int(input("enter the first number: "))
# num2=int(input("enter the second number: "))
# print(f" Before Swap  frist number = {num1} and second number = {num2}")
# num1,num2 = num2,num1
# print(f"After Swap frist number = {num1} and second number = {num2}")

###########################################################################


# Exercise 5 – Area of rectangle
# Length aur breadth input lo aur area calculate karo.
# Formula: Area = Length × Breadth

# length = float(input("Enter the length of the Rectangle : "))
# breadth = float(input("Enter the breadth of the Rectangle : "))
#
# print("Total area of rectangle =",length*breadth)

###########################################################################

# Exercise 6 – Type conversion
# "250" ko integer mein convert karo aur usmein 50 add karo.

# num = "250"
# print(int(num)+50)
##########################################################################
#
# Exercise 7 – Mini introduction program
# Apna naam, education, skills aur career goal Python variables mein store karke professional introduction print karo.

name = "Sandeep Bharat "
city = "Seoni , Madhay Pradesh"
year = 2026
education = "Master of computer applications"
marks = 7.36
skill = ["Python", "Django", "Flask", "REST API", "HTML", "CSS"]

print(f"Hi \nMy Name is {name}\nI am from {city} and curently staying in Hydrabad")
print(f"I have complete my {education} from RDVV, jabalpur in {year} with a CGPA of {marks} ")
print(f"My technical skills include {', '.join(skill)}.")

###########################################################################
