# Beginnier Level Completed 

# Sample calculator python 
print("Simple Calculator")
print("1. Additional")
print("2. Subtraction")
print("3. multiplication")
print("4. division")

choice = input("Enter your choice(1/2/3/4):")

num1 = float(input("Enter a first numbers:"))

num2 = float(input("Enter a second numbers:"))

if choice == "1":
    result = num1 + num2
    print("Result:",result)

elif choice == "2":
    result = num1 - num2
    print("result:",result)

elif choice == "3":
    result = num1 * num2
    print("Result:",result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("Result:",result)
    else:
        print("Error: Division by zero")
else:
    print("invaild input") 

# Words projects 
# user selects operational 
# program ask two numbers
# python performs calculator 
# result is displayed
# python input/output
# if-else conditional 
# basic arithmetic operation 
# Beginnier program logic   




            


