# validators.py

import re
from datetime import datetime


def validate_email(email):
    """Pārbauda vai e-pasts ir derīgs."""
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


def validate_phone(phone):
    """Pārbauda vai telefona numurs ir derīgs (8 cipari)."""
    return phone.isdigit() and len(phone) == 8


def validate_age(age):
    """Pārbauda vai vecums ir no 0 līdz 120."""
    return age.isdigit() and 0 <= int(age) <= 120


def validate_password(password):
    """Parolei jābūt vismaz 8 simboli un saturēt ciparu."""
    return len(password) >= 8 and any(char.isdigit() for char in password)


def validate_date(date_text):
    """Pārbauda vai datums ir formātā YYYY-MM-DD."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False