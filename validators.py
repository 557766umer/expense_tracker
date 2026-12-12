from datetime import datetime
import math


def get_amount(prompt_text="Enter amount: "):
    while True:
        raw = input(prompt_text).strip()
        try:
            amount = float(raw)
        except ValueError:
            print("Enter a valid number.")
            continue

        if math.isnan(amount) or math.isinf(amount) or amount <= 0:
            print("Amount must be greater than zero.")
            continue

        return round(amount, 2)


def get_date(prompt_text="Enter date (YYYY-MM-DD or blank for today): "):
    while True:
        raw = input(prompt_text).strip()
        if raw == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            parsed = datetime.strptime(raw, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Use YYYY-MM-DD format or leave blank.")


def get_text(prompt_text="Enter note: ", fallback="general"):
    text = input(prompt_text).strip()
    if text == "":
        return fallback
    return text.replace(",", " ")