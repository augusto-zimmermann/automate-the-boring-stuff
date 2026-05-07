import random

print('Guess the coin toss! Enter heads or tails:')

toss = random.randint(0, 1) # 0 is tails, 1 is heads
guess = int(input('>'))

while True:
    try:
        if toss == guess:
            print('You got it!')
            break
        else:
            print('Nope! Guess again!')
            guess = int(input('>'))
            if toss == guess:
                print('You got it!')
            else:
                print('Nope. You are really bad at this game.')
            break
    except:
        ValueError('Put either 0 or 1') # Does not work for whatever reason, debugging (lol) needed