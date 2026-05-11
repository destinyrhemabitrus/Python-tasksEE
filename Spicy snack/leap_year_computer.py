""" Question 5 """
#1.0 collect year
#1.1 save year in year
#2.0 if year divided by 4 has no remainder print: Leap year
#2.1 if year divided by 4 has remainder print: No a Leap year
#

year = int(input("Enter year"))

if(year%4 == 0):
    print("Leap year")
else: print("Not a Leap year")
