import re


def validate_phone(phone: str) -> str | None:
    """Telefon raqamni tekshiradi va +998XXXXXXXXX formatga o'tkazadi."""
    digits = re.sub(r"\D", "", phone)
    if digits.startswith("998") and len(digits) == 12:
        return f"+{digits}"
    if digits.startswith("0") and len(digits) == 9:
        return f"+998{digits[1:]}"
    if len(digits) == 9:
        return f"+998{digits}"
    return None


def format_price(price: int, currency: str = "UZS") -> str:
    """Narxni o'qilishi oson formatga o'tkazadi."""
    if currency == "USD":
        return f"${price:,}".replace(",", " ")
    return f"{price:,}".replace(",", " ") + " so'm"
