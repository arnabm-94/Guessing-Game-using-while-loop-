import random 
jackpot = random.randint(1, 10)

guess = int (input ("Enter your number : "))
counter = 1 

while guess != jackpot:
    if guess < jackpot:
        print ("Wrong Guess ! Guess Higher !")
    else:
        print ("Guess Lower")

    guess = int (input("Guess again !!  "))
    counter += 1

print ("Correct Guess ! You've hit the Jackpot !")
print ("You took", counter, "Attempts")

