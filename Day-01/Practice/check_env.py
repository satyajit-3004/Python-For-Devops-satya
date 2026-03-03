# Get the enviroment from usern and print it

env = input("Enter the enviroment: ") # Taking input from user(keyboard)
# print("The user input enviroment is:", env)

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# print("Multiplicationn is:", a*b)
# print("Addition is:", a+b)
# print("Subtraction is:", a-b)
# print("Division is:", a/b)

# Conditional Statements
if env == "prod":
    print("Don't deploy on friday")
elif env == 'stg':
    print("Take backup & test well")
elif env == 'Test':
    print("Test it well")
else:
    print("Safe to deploy any day")







 