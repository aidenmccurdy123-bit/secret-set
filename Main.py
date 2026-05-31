import random

set = {}
discovered_set = {}

for i in range(5):
    n = random.randint(1, 20)
    set.add(n)

guess = input("Guess what number is in the secret set.")

if guess in set:
    if guess not in discovered_set:
        discovered_set.add(guess)
        print("You found a correct number!")
    else:
        print("you already found this number!")
else:
    print("This number is not in the secret set.")
    