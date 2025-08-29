from operator import truediv

import art


def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def divide(n1,n2):
    return n1 /n2

operation = {
    "+":add,
    "-":subtract,
    "/": divide
}

def calculator():
    print(art.logo)
    should_acumulate = True
    num1= int(input("enter your first number:"))

    while should_acumulate:
        for symbol in operation:
            print(symbol)
        operation_symbol =input("enter your operation(+,-,/)")
        num2 =int(input("enter your second number:"))
        answer = operation[operation_symbol](num1,num2)

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n' to start a new calculation: ")

        if choice =="y":
            num1 = answer
        else:
            should_acumulate = False
            print("\n"*30)
            calculator()

calculator()



