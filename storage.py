TXT_FILE = "notes_log.txt"
CSV_FILE = "expenses_log.csv"


def save_expense_line(entry_date, category, amount, note, filename=CSV_FILE):
    line = f"{entry_date},{category},{amount:.2f},{note}\n"
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(line)
        print("Saved to CSV.")
    except OSError as err:
        print("File write error:", err)


def save_note_line(note_text, filename=TXT_FILE):
    stamp = f"{note_text.strip()}\n"
    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(stamp)
        print("Saved to text log.")
    except OSError as err:
        print("Text log error:", err)


def print_text_log(filename=TXT_FILE):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            has_any = False
            for line in f:
                cleaned = line.strip()
                if cleaned != "":
                    print("-", cleaned)
                    has_any = True
            if not has_any:
                print("Text log is empty.")
    except FileNotFoundError:
        print("No text log found yet.")
    except OSError as err:
        print("Error reading text log:", err)