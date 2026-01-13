# a program using match case that simulates a simple calculator
"""
- Ask the user for two numbers and an operator(+,-,*,/)
- Perform the operation using match case
"""

n1=int(input("Enter the first number: "))
n2=int(input("Enter the last number: "))

op=input("Enter an Operator (+,-,*,/): ")  #op=operator

match op:
    case "+":
        print(n1,"+",n2)
        print(n1+n2)
    case "-":
        print(n1,"-",n2)
        print(n1-n2)
    case "*":
        print(n1,"*",n2)
        print(n1*n2)
    case "/":
        print(n1,"/",n2)
        print(n1/n2)
  
