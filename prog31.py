import random
playing = True
number = str(random.randint(10, 20))

print("I will genarate a number between 10 and 20 and you will try to guess the number!!")
print("The game ends when you guess the correct number genarated")

while playing:
    guess = input("Give your BEST guess: \n")
    if number == guess:
        print("You are correct")
        print("The number is", number)
        break
    else:
        print("OH NO , You are incorrect :(")