number1 = float( input("Enter First Number: ") )
number2 = float( input("Enter Second Number: ") )
operator = input("Select Operation [ +, -, *, / ] : ")

match operator:
    case "+":
        result = number1 + number2
    case "-":
        result = number1 - number2 
    case "*":
        result = number1 * number2 
    case "/":
        if number2 == 0:
            result = "Divide by 0 is not allowed"
        else:
            result = number1 / number2 
    case _:
        result = "Invalid operation"

print(f"{ number1 } { operator } { number2 } : { result }") 