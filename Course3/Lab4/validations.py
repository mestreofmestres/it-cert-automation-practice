#!/usr/bin/env python3

import re

def validate_user(username, minlen):
    import re



def validate_user(username, minlen):

    """Checks if the received username matches the required conditions."""

    if type(username) != str:

        raise TypeError("username must be a string")

    if minlen < 1:

        raise ValueError("minlen must be at least 1")

    

    # Usernames can't be shorter than minlen

    if len(username) < minlen:

        return False

    

    # Usernames must start with a letter (a-z) and can only use letters,

    # numbers, dots, and underscores for the remaining characters.

    # The 're.match' function attempts to match the pattern only at the start of the string.

    if not re.match('^[a-z][a-z0-9._]*$', username):

        return False

    

    # The separate check for the first character being a number is no longer needed

    # because the regex now explicitly requires the first character to be [a-z].

    # if username[0].isnumeric():

    #     return False 

    

    return True



# --- Test Cases ---



# Should return True (Valid)

print(f"'user_name1': {validate_user('user_name1', 5)}")



# Should return False (Starts with number - blocked by new regex)

print(f"'1username': {validate_user('1username', 5)}") 



# Should return False (Starts with dot - blocked by new regex)

print(f"'.user': {validate_user('.user', 4)}") 



# Should return False (Starts with underscore - blocked by new regex)

print(f"'_user': {validate_user('_user', 4)}")
print(validate_user("blue.kale", 3)) # True

print(validate_user(".blue.kale", 3)) # Currently True, should be False

print(validate_user("red_quinoa", 4)) # True

print(validate_user("_red_quinoa", 4)) # Currently True, should be False

