""" Question 4"""
weight = int(input("Enter your weight in kg" + " "))
height = int(input("Enter your height in Meters" + " "))
bmi = weight/(height * height)

if(bmi < 18.5):
    print("Underweight")
elif(bmi <= 24.9):
    print("Normal")
elif(bmi <= 29.9):
    print("Overweight")
elif(bmi >= 30):
    print("Obese")
