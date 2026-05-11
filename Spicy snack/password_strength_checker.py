""" Question 4 """
#1.0 collect password
#1.1 save password 
#2.0 if password is Greater that 6 character but less than or equal to 10 ⇒ Medium
#2.1 if password is Less than 6 ⇒ Weak
#2.2 if password is Greater than 10 ⇒ Strong
#2.3 if password is Lessa than 1 ⇒ is invalid

password = input("Enter your password")

if(len(password) > 6 and len(password) <= 10):
    print("Medium")
elif(len(password) >= 1 and len(password) <= 6):
    print("Weak")
elif(len(password) > 10):
    print("Strong")
elif(len(password) < 1):
    print("is invalid")
