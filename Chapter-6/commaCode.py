spam = ['apples', 'bananas', 'tofu', 'cat']
two = ['one', 'two']
empty = []

def comma(items:list):
    """
    Takes a list value as an argument and returns a string with all the items separated by a comma and a space, with *and* inserted before the last item. 
    
    For example, passing the list ['apples', 'bananas', 'tofu', 'cat'] to the function would return 'apples, bananas, tofu, and cats'.
    """
    if not items:
        return ''
    if len(items) == 1:
        return str(items[0])
    else:
        return ', '.join(str(item) for item in items [:-1]) + ' and ' + str(items[-1])
        
print(comma(spam))
print(comma(two))
print(comma(['one']))
print(comma(empty))
