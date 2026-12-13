
"""Week 1 exercises: Python fundamentals.

Complete each function below. Remove the `raise NotImplementedError`
line and write your code. Run the tests with:  python -m pytest
"""


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit and return the result."""
    return (celsius * 9 / 5) + 32


def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius and return the result."""
    return (fahrenheit - 32) * 5 / 9


def receipt_total(subtotal, tax_rate, tip_rate):
    """Return the receipt total, rounded to 2 decimals."""
    total = subtotal + (subtotal * tax_rate) + (subtotal * tip_rate)
    return round(total, 2)


def initials(full_name):
    """Return the initials of a full name, each followed by a dot."""
    return "".join(word[0].upper() + "." for word in full_name.split())


def reverse_word(word):
    """Return the word spelled backwards."""
    return word[::-1]


def count_vowels(text):
    """Return how many vowels are in the text."""
    vowels = "aeiouAEIOU"
    return sum(1 for letter in text if letter in vowels)
