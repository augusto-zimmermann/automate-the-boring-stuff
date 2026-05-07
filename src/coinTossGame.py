import random
import logging
import sys

logging.disable(logging.CRITICAL)

logging.basicConfig(level=logging.DEBUG, format=' %(asctime)s - %(levelname)s - %(message)s')
logging.debug('Start of program')

print('Guess the coin toss! Enter heads or tails:')

toss = random.randint(0, 1) # 0 is tails, 1 is heads
logging.debug(f'Toss equals: {toss}')

while True:
    try:
        guess = int(input('>'))
        logging.debug('guess is: ' + str(guess))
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
    except ValueError:
        print('Put either 0 or 1')
    except KeyboardInterrupt:
        sys.exit()