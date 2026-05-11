""" Question 2 """
#1.0 collect first score
#1.1 save first score
#2.0 collect second score
#2.1 save second score
#3.0 collect third score
#3.1 save third score
#4.0 sum score one, score 2 and score three
#4.1 save sum in total_score
#5.0 Divide total_score by 3
#5.1 Save result of Division in average_score
#6.0 if average_score is greater than or equal to 90 but less than or equal to 100 print A
#6.1 if average_score is greater than or equal to 80 but less than  than 90 print B
#6.2 if average_score is greater than or equal to 70 but less than 80 print c
#6.3 if average_score is greater than or equal to 60 but less than 70 print d
#6.4 if average_score is greater than or equal to 0 but less than 60 print F

score_one = int(input("Enter first score"))
score_two = int(input("Enter second score"))
score_three = int(input("Enter third score"))

total_score = score_one + score_two + score_three
average_score = total_score/3

if(90 <= average_score <= 100):
    print("A")
if(80 <= average_score < 90):
    print("B")
if(70 <= average_score < 80):
    print("C")
if(60 <= average_score < 70):
    print("D")
if(0 <= average_score < 60):
    print("F")
