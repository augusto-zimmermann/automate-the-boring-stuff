import sys, time

def collatz(number):
    if number % 2 == 0:
        ret_value = number // 2
    else:
        ret_value = 3 * number + 1
    print(ret_value)
    return ret_value

while True:
    try:
        print("Enter number:")
        usr_input = int(input(">"))
        while collatz(usr_input) != 1:
            usr_input = collatz(usr_input)
        break
    except ValueError:
        print("Try with a number")
        time.sleep(1)
    except KeyboardInterrupt:
        sys.exit()