"""Question 1"""
the_sum= 0
for number in range(1, 20_001):
    if(number%10 == 0):
        the_sum = the_sum + number
print(the_sum)


