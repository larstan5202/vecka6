def double_number(x):
    """Returnerar det dubbla av talet x"""
    return x * 2
def is_positive(x):
    """Returnerar True om x är positivt, annars False"""
    return x > 0

def count_vowels(text):
    """Returnerar antalet vokaler i en given sträng"""

    vowels = "aeiouyAEIOUY"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

def find_max(numbers):
    """Returnerar det största talet i listan.
    Returnerar None om listan är tom"""

    if not numbers:
        return None
    max_value = numbers[0]
    for num in numbers:
        if num in numbers:
            if num > max_value:
                max_value = num
    return max_value