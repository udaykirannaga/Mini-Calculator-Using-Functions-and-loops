# Simple Calculator for Biginners

# Mini Calculator using functions and loops

# Function for each operation
def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Error! Division by Zero."
    return a/b
# Main program loop
while True:
    print("---------Welcome to Mini Calculator ----------")
    print("1.Additon")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.EXit ")
    choice=input("Enter your choice (1-5):")

    # Exit condition
    if choice=="5":
        print("Existing.....Thank You for your time ")
        break
    # Take inputs from the user
    number1=float(input("Enter your first number :"))
    number2=float(input("enter your second number :"))

    #checking the conditions by condtional statements (if,elif,else)
    if (choice=="1"):
        print("Result:",add(number1,number2))
    elif (choice=="2"):
        print("Result:",sub(number1,number2))
    elif (choice=="3"):
        print("Result:",multiply(number1,number2))
    elif (choice=="4"):
        print("Result:",divide(number1,number2))
    else:
        print("Invalid choice! Please select from 1-5.")



