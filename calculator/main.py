import random
from art import *


def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2


operators = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculate():
    print("Welcome to the calculator!\n")
    # print(cal_logo)
    n1 = int(input("Enter first number: "))

    calculate_finished = True
    while  calculate_finished:
        for operator in operators:
            print(operator)
        o = input("Select an operator: ")
        n2 = int(input("Enter second number: "))
        result = operators[o](n1, n2)
        print(f"{n1} {o} {n2} = {result}")
        with_result = input("Do you want to continue with the answer? (y/n) or type 'exit' for exit: ").lower()
        if with_result == "y":
            n1 = result
        elif with_result == "exit":
            calculate_finished = False
        else:
            calculate()

calculate()