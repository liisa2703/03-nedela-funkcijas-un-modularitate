# utils.py

def reverse_string(text):
    """Atgriež apgrieztu virkni."""
    return text[::-1]


def count_vowels(text):
    """Saskaita patskaņus tekstā."""
    vowels = "aeiouāēīūoAEIOUĀĒĪŪO"
    return sum(1 for char in text if char in vowels)


def is_even(number):
    """Pārbauda vai skaitlis ir pāra."""
    return number % 2 == 0


def factorial(n):
    """Aprēķina skaitļa faktoriālu."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def average(numbers):
    """Aprēķina saraksta vidējo vērtību."""
    return sum(numbers) / len(numbers)


def remove_duplicates(items):
    """Noņem dublikātus no saraksta."""
    return list(set(items))


def capitalize_words(text):
    """Padara katra vārda pirmo burtu lielu."""
    return text.title()


def find_max(numbers):
    """Atrod lielāko skaitli sarakstā."""
    return max(numbers)