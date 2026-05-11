"""Question 4"""
pass_count = 0
failure_count = 0
pass_mark = 45
for number in range(15):
    score = int(input(f"Enter score {number + 1} "))
    if(score >= pass_mark):
        pass_count = pass_count + 1
    else: 
        failure_count = failure_count + 1
print(f"{pass_count} Students passed while {failure_count} Students failed")                
    
