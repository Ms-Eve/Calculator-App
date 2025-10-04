from functions import *

print("What do you want to do?")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")    

choice = input("Enter your choice : ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == '1':
    addition(num1,num2)
elif choice == '2':
        subtraction(num1,num2)
elif choice == '3':
        multiplication(num1,num2)
elif choice == '4':
        division(num1,num2)
else:
        print("Invalid input")