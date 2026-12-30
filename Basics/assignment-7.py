number1 = float( input("Enter First Number: ") )
number2 = float( input("Enter Second Number: ") )
operator = input("Select Operation [ +, -, *, / ] : ")

if operator == "+":
  result = number1 + number2
elif operator == "-":
  result = number1 - number2
elif operator == "*":
  result = number1 * number2
elif operator == "/":
  if number2 == 0:
    result = "Divison by Zero is not allowed"
  else:
    result = number1 / number2
else: 
  result = "No valid Operation"

print(f"{number1} {operator} {number2}: { result }")