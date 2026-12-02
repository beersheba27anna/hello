def cipher_shift(plain_text: str, shift: int)->str:
    """
    "plain_text" - assumed string with only symbols of ASCII codes range(32, 127)
    updates code ASCII by adding shift number
    "shift" - any number (may be either a negative or a positive)
    minimal 32 - space
    maximal 126 - ~
    If shifted code exceeds maximal 126 value there should be cycling
        that is 126 + 1 = 32…And if shift is a negative number and 32 + (-1) = 126 
    returns string with the right shifted codes with cycling
    """
    minimum, maximum = 32, 126
    delta = maximum - minimum + 1
    result = ''
    for c in plain_text:
        result += chr(minimum + (ord(c) + shift - minimum) % delta)
    return result


def decipher_shift(cipher_text: str, shift: int)->str:
    """
    "cipher_text" - assumed string with only symbols of ASCII codes range(32, 127)
    updates code ASCII by subtracting shift number
    "shift" - any number (may be either a negative or a positive)
    minimal 32 - space
    maximal 126 - ~
    If shifted code is less than minimal 32 value there should be cycling
        that is 32 - 1 = 126…And if shift is a negative number and 126 - ( -1) = 32 
    returns string with the right shifted codes with cycling
    """
    return cipher_shift(cipher_text, -shift)