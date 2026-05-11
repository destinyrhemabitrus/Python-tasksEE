""" Question 3 """
#1.0 Collect first number
#1.1 save first number in number_one
#2.0 Collect second number
#2.1 save second number in number_two
#3.0 Collect an operator type
#3.1 save operator type in operator
#4.0 if operator is + sum number_one and number_two and print result
#4.1 if operator is - subtract number_one and number_two and print result
#4.2 if operator is / divide number_one and number_two and print result
#4.3 if operator is * multiply number_one and number_two and print result
#

number_one = int(input("Enter first number"))
number_two = int(input("Enter second number"))
operator = input("Enter an operator")

if(operator == "+"):
    result = number_one + number_two
    print(result)
elif(operator == "-"):
    result = number_one - number_two
    print(result)
elif(operator == "/"):
    result = number_one / number_two
    print(result)
elif(operator == "*"):
    result = number_one * number_two
    print(result)
else: print("invalid operator")


