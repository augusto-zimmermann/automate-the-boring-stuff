import logging

#logging.disable(logging.CRITICAL) # Disable specific levels of logging, leave close to import

# You can pass a filename to basicConfig to write the log to a file, or leave it empty to show it in the shell
logging.basicConfig(filename='myProgramLog.txt', level=logging.DEBUG, format=' %(asctime)s - %(levelname)s - %(message)s')  
logging.debug('Start of program')

def factorial(n):
    logging.debug('Start of factorial(' + str(n) + ')')
    total = 1
    for i in range(1, n + 1):
        total *= i
        logging.debug('i is ' + str(i) + ', total is ' + str(total))
    logging.debug('End of factorial(' + str(n) + ')')
    return total
print(factorial(5))
logging.debug('End of program') # Every logging.etc won't show up in the final program

# Level         # Logging function      # Description
# DEBUG         # logging.debug()       # The lowest level, used for small details. Usually, you’ll care about these messages only when diagnosing problems
# INFO          # logging.info()        # Used to record information about general events in your program or to confirm that it’s working at various points
# WARNING       # logging.warning()     # Used to indicate a potential problem that doesn’t prevent the program from working but might do so in the future
# ERROR         # logging.error()       # Used to record an error that caused the program to fail to do something
# CRITICAL      # logging.critical()    # The highest level, used to indicate a fatal error that has caused, or is about to cause, the pro gram to stop running entirely
