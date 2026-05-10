number1 = float(input("First number: "))
oper = input("+ - * / or q for quit: ")

if oper == "q":
    quit()

number2 = float(input("Second number: "))

if oper == "+":
   print(number1 + number2)
elif oper == "-":
    print(number1 - number2)
elif oper == "*":
    print(number1 * number2)
elif oper == "/":
    print(number1 / number2)

else:
    print("invalid operator")