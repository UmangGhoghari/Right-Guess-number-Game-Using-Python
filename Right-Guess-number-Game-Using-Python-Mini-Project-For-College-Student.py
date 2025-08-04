# Insta : @Umang.66
# inst 2 : @thelatenightcoder

import random

n = random.choice([1,2,3,4,5])
print("GUESS THE NUMB FROM 1 TO 10 : ")

num = -1
counter = 0




print("PLAYER 1 ROUND : ")
while(num != n):
    num = int(input("Enter number : "))
    
    if (num != n):
        
        print("Guess AGAIN 😭 : ")
    
    counter = counter + 1

    
    if (num == n):
        print("Perfect GUESS 🥳 :")
        print(f"Your Attemp Is {counter}")
        
        
