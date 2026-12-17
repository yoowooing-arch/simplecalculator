print("- To subtract.")
print("+ To plus.")
print("/ To divided by.")
print("% To get remainder.")
print("* To multiply.")

def calculator():
    number1 = float(input("Enter number1: "))
    operator = input("Enter operator: ")
    number2 = float(input("Enter number2: "))
    try:
        if operator == '-':
            return number1 - number2
        if operator == '+':
            return number1 + number2
        if operator == '*':
            return number1 * number2
        if operator == '/':
            if number2 == 0:
                return "undefined"
        else:
            return number1 / number2
        if operator == '%':
            if number2 == 0:
                return "undefined"
            else:
                return number1 % number2
        else:
            return "invalid operator"
    except ValueError:
        print("PLEASE ENTER A VALID NUMBER!")

print(calculator())