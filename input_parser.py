from emitter import Emitter
from receiver import Receiver
from mirror import Mirror

'''
Name:   Wenqiao Zhang
SID:    540434437
Unikey: wzha0623

input_parser - A module that parses the inputs of the program. 
We define parsing as checking the validity of what has been entered 
to determine if it's valid. If it's not valid, an appropriate message 
should be printed. Whenever we retrieve input in the program, we 
should be using functions from this module to validate it.

You are free to add more functions, as long as you aren't modifying the
existing scaffold.
'''


def parse_size(user_input: str) -> tuple[int, int] | None:
    # only requires implementation once you reach GET-MY-INPUTS
    '''
    Checks if user_input is a valid input for the size of the circuit board by
    performing the following checks:
      1)  user_input contains exactly 2 tokens. If there are 2 tokens, we
          interpret the first token as width and the second token as height for
          the remaining checks.
      2)  width is an integer.
      3)  height is an integer.
      4)  width is greater than zero.
      5)  height is greater than zero.

    Parameters
    ----------
    user_input - the user input for the circuit's board size

    Returns
    -------
    If all checks pass, returns a tuple containing the width and height of
    the circuit board.
    Else, if at any point a check fails, prints an error message stating the cause
    of the error and returns None, skipping any further checks.

    Example 1:
    >>> size = parse_size('18 0')
    Error: height must be positive
    >>> size
    None

    Example 2:
    >>> size = parse_size('18 6')
    >>> size
    (18, 6)
    '''
    ls = user_input.strip(" ").split(" ")
    if len(ls) != 2:
        print("Error: <width> <height>")
        return None
    elif not ls[0].strip("-").isnumeric():
        print("Error: width is not an integer")
        return None
    elif not ls[1].strip("-").isnumeric():
        print("Error: height is not an integer")
        return None
    elif not (ls[0].isnumeric() and int(ls[0]) > 0):
        print("Error: width must be greater than zero")
        return None
    elif not (ls[1].isnumeric() and int(ls[1]) > 0):
        print("Error: height must be greater than zero")
        return None
    else:
        t = (int(ls[0]),int(ls[1]))

        return t

    
    


def parse_emitter(user_input: str) -> Emitter | None:
    # only requires implementation once you reach GET-MY-INPUTS
    '''
    Checks if user_input is a valid input for creating an emitter by
    performing the following checks in order for any errors: 
      1)  user_input contains exactly 3 tokens. If there are 3 tokens, we 
          interpret the first token  as symbol, the second token as x and the 
          third token as y for the remaining checks.
      2)  symbol is a character between 'A' to 'J'. 
      3)  x is an integer.
      4)  y is an integer.
      5)  x is greater than 0.
      6)  y is greater than 0

    Parameters
    ----------
    user_input - the user input for creating a new emitter

    Returns
    -------
    If all checks pass, returns a new Emitter instance with the specified
    symbol, x and y position set.
    Else, if at any point a check fails, prints an error message stating the cause
    of the error and returns None, skipping any further checks.
    '''
    if user_input != '':
        ls = user_input.strip(" ").split(" ")
        if len(ls) != 3:
            print("Error: <symbol> <x> <y>")
            return None
        elif not (ls[0] == 'A' or ls[0] == 'B' or ls[0] == 'C' or ls[0] == 'D' or ls[0] == 'E' or ls[0] == 'F' or ls[0] == 'G' or ls[0] == 'H' or ls[0] == 'I' or ls[0] == 'J'):
            print("Error: symbol is not between 'A'-'J'")
            return None
        elif not ls[1].strip("-").isnumeric():
            print("Error: x is not an integer")
            return None
        elif not ls[2].strip("-").isnumeric():
            print("Error: y is not an integer")
            return None
        elif not ls[1].isnumeric():
            print("Error: x cannot be negative")
            return None
        elif not ls[2].isnumeric():
            print("Error: y cannot be negative")
            return None
        else:
            e = Emitter(ls[0],int(ls[1]),int(ls[2]))
            return e


def parse_receiver(user_input: str) -> Receiver | None:
    # only requires implementation once you reach GET-MY-INPUTS
    '''
    Identical to parse_emitter, with the only differences being
    that the symbol must be between 'R0' to 'R9', and that a new Receiver
    instance is returned if all checks pass.

    Parameters
    ----------
    user_input - the user input for creating a new receiver

    Returns
    -------
    If all checks pass, returns a new Receiver instance with the specified
    symbol, x and y position set.
    Else, if at any point a check fails, prints an error message stating the cause
    of the error and returns None, skipping any further checks.    
    '''
    ls = user_input.strip(" ").split(" ")
    if len(ls) != 3:
        print("Error: <symbol> <x> <y>")
        return None
    elif not (ls[0] == 'R0' or ls[0] == 'R1' or ls[0] == 'R2' or ls[0] == 'R3' or ls[0] == 'R4' or ls[0] == 'R5' or ls[0] == 'R6' or ls[0] == 'R7' or ls[0] == 'R8' or ls[0] == 'R9'):
        print("Error: symbol is not between R0-R9")
        return None
    elif not ls[1].strip("-").isnumeric():
        print("Error: x is not an integer")
        return None
    elif not ls[2].strip("-").isnumeric():
        print("Error: y is not an integer")
        return None
    elif not ls[1].isnumeric():
        print("Error: x cannot be negative")
        return None
    elif not ls[2].isnumeric():
        print("Error: y cannot be negative")
        return None
    else:
        r = Receiver(ls[0],int(ls[1]),int(ls[2]))
        return r


def parse_pulse_sequence(line: str) -> tuple[str, int, str] | None:
    # only requires implementation once you reach RUN-MY-CIRCUIT
    '''
    Checks if line is valid for setting the pulse sequence of an emitter by
    performing the following checks in order for any errors:
      1)  line contains exactly 3 tokens.
          If there are 3 tokens, we interpret the first token as symbol, the
          second token as frequency and the third token as direction for the
          remaining checks.
      2)  symbol is a character between 'A' to 'J'.
      3)  frequency is an integer.
      4)  frequency is greater than zero.
      5)  direction is either 'N', 'E', 'S' or 'W'.

    Parameters
    ----------
    user_input - the user input for setting the pulse sequence of an emitter

    Returns
    -------
    If all checks pass, returns a tuple containing the specified symbol,
    frequency and direction which can be used for setting the pulse sequence
    of the emitter.
    Else, if at any point a check fails, prints an error message stating the cause
    of the error and returns None, skipping any further checks.    
    '''
    ls = line.split(" ")
    if len(ls) != 3:
        print("Error: <symbol> <frequency> <direction>")
        return None
    elif not (ls[0][0] >= 'A' and ls[0][0] <= 'J'):
        print("Error: symbol is not between 'A'-'J'")
        return None
    elif not ls[1].strip("-").isnumeric():
        print("Error: frequency is not an integer")
        return None
    elif not ls[1].isnumeric():
        print("Error: frequency must be greater than zero")
        return None
    elif not ((ls[2] == "N") or (ls[2] == "S") or (ls[2] == "W") or (ls[2] == "E")):
        print("Error: direction must be 'N', 'E', 'S' or 'W'")
        return None
    else:
        t = (ls[0],int(ls[1]),ls[2])
        return t


def parse_mirror(user_input: str) -> Mirror | None:
    # only requires implementation once you reach ADD-MY-MIRRORS
    '''
    Checks if user_input is a valid input for creating a mirror by performing
    the following checks in order for any errors:
      1)  user_input contains exactly 3 tokens. If there are 3 tokens, we
          interpret the first token  as symbol, the second token as x and the
          third token as y for the remaining checks.
      2)  symbol is either '/', '\', '>', '<', '^', or 'v'.
      3)  x is an integer.
      4)  y is an integer.
      5)  x is greater than 0.
      6)  y is greater than 0.

    Parameters
    ----------
    user_input - the user input for creating a mirror

    Returns
    -------
    If all checks pass, returns a new Mirror instance with the specified
    symbol, x and y position set.
    Else, if at any point a check fails, prints an error message stating the cause
    of the error and returns None, skipping any further checks.    
    '''
    ls = user_input.split(" ")
    if len(ls) != 3:
        print("Error: <symbol> <x> <y>")
        return None
    elif not (ls[0] == '/' or ls[0] == '\\' or ls[0] == '>' or ls[0] == '<' or ls[0] == '^' or ls[0] == 'v'):
        print("Error: symbol must be '/', '\\', '>', '<', '^' or 'v'")
        return None
    elif not ls[1].strip("-").isnumeric():
        print("Error: x is not an integer")
        return None
    elif not ls[2].strip("-").isnumeric():
        print("Error: y is not an integer")
        return None
    elif not ls[1].isnumeric():
        print("Error: x cannot be negative")
        return None
    elif not ls[2].isnumeric():
        print("Error: y cannot be negative")
        return None
    else:
        m = Mirror(ls[0],int(ls[1]),int(ls[2]))
        return m
