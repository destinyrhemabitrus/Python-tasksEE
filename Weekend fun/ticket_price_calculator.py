""" Question 3"""
age = int(input("Enter your age" + " "))

if(age <= 4):
    print("Free")
elif(age <= 12):
    print("$5")
elif(age <= 64):
    print("$12")
elif(age >= 64):
    print("$8")
