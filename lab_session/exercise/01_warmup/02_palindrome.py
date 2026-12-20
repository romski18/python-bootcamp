from operator import truediv


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards
    Ignore case, spaces, and punctuation
    """
    clean_text = ""

    for char in text.lower():
        if char.isalnum():
            clean_text += char

    return clean_text == clean_text[::-1]

print(is_palindrome("racecar"))  # True
print(is_palindrome("Level"))  # True
print(is_palindrome("Never odd or even"))  # True
print(is_palindrome("Was it a car or a cat I saw?"))  # True
print(is_palindrome("python"))  # False
