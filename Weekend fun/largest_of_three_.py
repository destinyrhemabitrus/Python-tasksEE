""" Question 2"""
a = int(input("Enter first integer" + " "))
b = int(input("Enter second integer" + " "))
c = int(input("Enter third integer" + " "))

largest = a
if(b > largest):
    largest = b
if(c > b):
    largest = c
print(largest)
