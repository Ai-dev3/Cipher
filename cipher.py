
def Shift(msg: str, select_char: str, shift_char: int, i: int):
    """
    Shifts a character in the message by a specified amount.
    msg -> The message being changed.
    select_char -> The character that will be shifted.
    shift_char -> The index of the character being shifted.
    i -> The number of positions to shift the character.
    :return: it returns msg after it was changed by the transformation.
    """
    ch2 = chr((ord(select_char) - ord('A') + i) % 26 + ord('A'))
    msg = msg[0:shift_char] + ch2 + msg[shift_char+1::]
    return(msg)


def Rotate(select: str, shift_char: int, msg: str):
    """
    Rotates the string to the right(+) or left(-) depending on the value
    msg -> The message being changed.
    shift_char -> the amount of characters being shifted.
    i -> The number of positions to shift the character.
    :return: it returns msg after it was changed by the transformation.
    """
    if shift_char > 0:
        msg = msg[-shift_char:] + msg[:-shift_char]
    elif shift_char < 0:
        shift_char = -shift_char
        msg = msg[shift_char:] + msg[:shift_char]
    return(msg)


def Duplicate(msg: str, shift_char: int, i: int):
    """
    Duplicates a character, i amount of times.
    msg -> The message being changed.
    shift_char -> the positon of the character being duplicated.
    i -> The number of times the character is duplicated.
    :return: it returns string msg after it was changed by the transformation.
    """
    msg = msg[0:shift_char] + msg[shift_char]*i + msg[shift_char:]
    return(msg)

def unduplicate(msg: str, shift_char: int, i: int):
    """
    removes a character, i amount of times.
    msg -> The message being changed.
    shift_char -> the positon of the character being removed.
    i -> The number of characters being removed.
    :return: it returns string msg after it was changed by the transformation.
    """
    msg = msg[0:shift_char] + msg[shift_char+i:]
    return(msg)


def Swap(msg: str, shift_char: int, i: int):
    """
    swaps the position of two characters.
    msg -> The message being changed.
    shift_char -> the position of a character being swapped
    i -> the position of a character being swapped
    :return: it returns string msg after it was changed by the transformation.
    """
    if shift_char > i:
        x = shift_char
        shift_char = i
        i = x    
    msg = msg[0:shift_char] + msg[i] + msg[shift_char+1:i] + msg[shift_char] + msg[i+1:]
    return (msg)
