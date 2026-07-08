import random
selected_number = random.randint(1,100)
print("Welcome to Number Guessing Game")
while True:
    guess = int(input("guess the number: "))
    if guess<selected_number:
        print("too small")
    elif guess>selected_number:
        print("too large")
    else:
        print("Congrats you win the match")
        break
