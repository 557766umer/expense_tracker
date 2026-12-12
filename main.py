from datetime import datetime
from reports import show_totals
from storage import print_text_log, save_expense_line, save_note_line
from validators import get_amount, get_date, get_text


def run():
    session_start = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Session started:", session_start)

    while True:
        print("\n1. Add Expense")
        print("2. Add Quick Note")
        print("3. View Totals")
        print("4. View Text Notes")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            d = get_date()
            cat = get_text("Category: ", "general").lower()
            amt = get_amount("Amount: ")
            note = get_text("Note: ", "none")
            save_expense_line(d, cat, amt, note)
        elif choice == "2":
            note = get_text("Write a note: ", "")
            if note != "":
                save_note_line(note)
            else:
                print("Empty note skipped.")
        elif choice == "3":
            show_totals()
        elif choice == "4":
            print_text_log()
        elif choice == "5":
            print("Done.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    run()