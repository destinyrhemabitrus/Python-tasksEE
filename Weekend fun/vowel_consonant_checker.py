""" Question 8"""
letter = input("Enter a letter")
if letter.isalpha():
    if(letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u"):
        print("vowel")
    elif(letter != "a" and letter != "e" and letter != "i" and letter != "o" and letter != "u"):
        print("Consonant")

else: print("Invalid input")
