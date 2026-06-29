import random
print("ROCK, PAPER, SCISSOR game")
options=["rock","paper","scissor"]
user=input("enter your choice: ").lower()
computer=random.choice(options)
print("COMPUTER: ", computer)

# tie case
if user==computer:
    print("its a tie")

# your win
elif user=="rock" and computer=="scissor":
    print("you win")
elif user=="paper" and computer=="rock":
    print("you win")
elif user=="scissor" and computer=="paper":
    print("you win")    

#comp win
elif user=="rock" and computer=="paper":
    print("comp win")
elif user=="paper" and computer=="scissor":
    print("comp win")
elif user=="scissor" and computer=="rock":
    print("comp win")    

#invalid
else:
    print("invalid input")
