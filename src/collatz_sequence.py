def collatz(number):
    if number % 2 == 0:
        ret_value = number // 2
    else:
        ret_value = 3 * number + 1
    print(ret_value)
    return ret_value

print("Enter number")
usr_input = int(input(">"))

while collatz(usr_input) != 1:
    usr_input = collatz(usr_input)