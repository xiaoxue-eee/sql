import random 

number = random.randint(1, 10) # Random integer from 1 to 10
name = input("Input your name: ")
guess = int((input("I'm thinking of a number between 1 and 10. Take a guess: : ")))

count = 0

while guess != number:

    if number > guess : 
        print("Too low! Try a higher number.")
        count += 1
        guess = int(input("Guess again: "))
        if guess == number:
             print(f"Congratulations! You guessed the number! You have made", count, "attempts.")

    elif guess > number: 
        print("Too high! Try a lower number.")
        count +=1
        guess = int(input("Guess again: "))
    else:
            print(f"Congratulations", name ,"! You guessed the number! You have made", count ,"attempts.")

