import math
from storage import CSV_FILE


def show_totals(filename=CSV_FILE):
    count = 0
    total = 0.0
    highest = 0.0

    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                cleaned = line.strip()
                if cleaned == "":
                    continue

                # Split into 4 parts without storing in a list variable long-term
                parts = cleaned.split(",")
                if len(parts) < 3:
                    continue

                try:
                    amount = float(parts[2])
                except ValueError:
                    continue

                count += 1
                total += amount
                if amount > highest:
                    highest = amount
    except FileNotFoundError:
        print("No expense file found yet.")
        return
    except OSError as err:
        print("Error reading expense file:", err)
        return

    if count == 0:
        print("No valid expenses recorded yet.")
        return

    average = total / count
    ceil_total = math.ceil(total)
    floor_avg = math.floor(average)

    print("Entries:", count)
    print(f"Total: {total:.2f} (rounded up: {ceil_total})")
    print(f"Average: {average:.2f} (rounded down: {floor_avg})")
    print(f"Highest: {highest:.2f}")