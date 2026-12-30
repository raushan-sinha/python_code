# Types of these Details -
# name = "Justin"
# age = 67
# salary = 1400.0
# is_Active = True
# none_Type = None

# print(f"{type(name), type(age), type(salary), type(is_Active), type(none_Type)}")


# Type Conversion (Type Casting) - convert one data type into another.
# salary = 13000.00

# salary = str(salary)
# print(type(salary))

# Check Solutions -
# price = 99.50
# print(f"Type of {price} = {type(price)}")

# string = "100"
# integer = int(string)
# add = integer + 50
# print(f"Add: {add}")

# Take input from User -
# num_1 = int(input("Enter First number: "))
# num_2 = int(input("Enter Second number: "))
# sum = num_1 + num_2
# print(f"Sum of {num_1} & {num_2} is {sum}")


# Operators : Arithmetic
# a = 15
# b = 4

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a % b)
# print(a**b)

# Assignment Operators -
# x = 10

# x += 5
# x -= 5
# x *= 5
# x /= 5
# x //= 5
# x %= 5
# x **= 5

# print(x)


# Logical Operators - AND
# age = 18
# has_id = True
# print(age <= 23 and has_id == True)

# OR -
# is_Student = True
# is_Engineer = False
# print(is_Student or is_Engineer)

# NOT -
# is_Learning = False
# print(not is_Learning)


# Membership Operators -
# name = ["Justin", "Stephen", "James"]
# print("Justin" in name)
# print("David" not in name)
# print("Tony" in name)


# Practical Project: Simple Calculator -
# print("-------Simple Calculator-------")
# print("\n")

# num_1 = float(input("Enter First number: "))
# num_2 = float(input("Enter Second number: "))

# operator = input("Choose Operator: +, -, *, /: ").strip()

# # Switch case -
# match operator:
#     case "+":
#         print(f"Addition: {num_1 + num_2}")
#     case "-":
#         print(f"Subtraction: {num_1 - num_2}")
#     case "*":
#         print(f"Multiplication: {num_1 * num_2}")
#     case "/":
#         if num_2 == 0:
#             print("Invalid number!")
#         else:
#             print(f"Division: {num_1 / num_2}")
#     case _:
#         print("Invalid Operator!")


# Imagine a user sends a prompt to an AI chatbot -
# user_prompt = input("Ask something: ")

# if user_prompt != "":
#     print("Sending prompt to AI...")
# else:
#     print("Empty Prompt!")


# Check whether a number is even or odd using the modulus operator -
# number = int(input("Input a Positive number: "))

# if number % 2 == 0:
#     print("Even number")
# else:
#     print("Odd number")
