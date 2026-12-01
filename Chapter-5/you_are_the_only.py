raise Exception('This is the error message.')

# Assertions, exceptions, logging, and the debugger are all valuable tools to find and prevent bugs in your program. Assertions with the Python assertstatement are a good way to implement “sanity checks” that give you anearly warning when a necessary condition doesn’t hold true. Assertions areonly for errors that the program shouldn’t try to recover from, and theyshould fail fast. Otherwise, you should raise an exception.

# An exception can be caught and handled by the try and except state-ments. The logging module is a good way to look into your code while it’srunning, and it is much more convenient to use than the print() functionbecause of its different logging levels and its ability to log to a text file.

# The debugger lets you step through your program one line at a time.Alternatively, you can run your program at normal speed and have thedebugger pause execution whenever it reaches a line with a breakpoint set.Using the debugger, you can see the state of any variable’s value at any pointduring the program’s lifetime.

# Accidentally introducing bugs into your code is a fact of life, no matterhow many years of coding experience you have. These debugging tools andtechniques will help you write programs that work