import random


choices = ['rock','paper','sicssor']
user = input("Enter your choice:").lower()
computer = random.choice(choices)

if computer == user:
    print("Match Tie")
elif (computer== 'rock' and user== 'paper') or\
     (computer== 'sicssor' and user== 'rock') or\
     (computer== 'paper' and user== 'scissor'):
    
    print("You Win!") 
    
else:
    print("You Loose!")
