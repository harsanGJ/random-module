import random
playing = True
number = str(random.randint(10,20))
print("iwill generat a number from 10 20,and you have to gess the number on diget at time")
print("the game end when you get 1 hero")
while playing:
    guess = input("give me your best guess! \n")
    if number == guess:
        print("you win the game")
        print("the number was",number )

        break
    else:
        print("your guess is't quit right try again. \n")