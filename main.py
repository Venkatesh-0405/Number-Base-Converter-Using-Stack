"""Number Base Converter Using Stack."""


class Stack:
    """A stack (Last In, First Out) managed with a 'top' variable."""

    def __init__(self):
        self.items = []   # storage slots
        self.top = -1     # index of the top element, -1 means empty

    def push(self, item):
        """Place an item on the top of the stack."""
        self.top += 1
        if self.top == len(self.items):
            self.items.append(item)       # create a new slot
        else:
            self.items[self.top] = item   # reuse a free slot

    def pop(self):
        """Remove and return the top item, or None if the stack is empty."""
        if self.is_empty():
            return None
        item = self.items[self.top]
        self.top -= 1
        return item

    def peek(self):
        """Return the top item without removing it, or None if empty."""
        if self.is_empty():
            return None
        return self.items[self.top]

    def is_empty(self):
        return self.top == -1

    def display(self):
        """Print the stack from top to bottom."""
        if self.is_empty():
            print("Stack is empty")
            return
        for index in range(self.top, -1, -1):
            print(self.items[index])


class BaseConverter:
    """Converts a non-negative decimal integer using repeated division."""

    DIGITS = "0123456789ABCDEF"

    def convert(self, number, base):
        if number == 0:
            return "0"
        stack = Stack()
        # Push each remainder; the first one pushed is the rightmost digit
        while number > 0:
            stack.push(self.DIGITS[number % base])
            number //= base
        # Pop in LIFO order to read the digits from left to right
        result = ""
        while not stack.is_empty():
            result += stack.pop()
        return result


class ConverterApp:
    """The menu-driven application and its history."""

    BASES = {"1": (2, "Binary"), "2": (8, "Octal"), "3": (16, "Hexadecimal")}
    MAX_DIGITS = 100   # longest number accepted

    def __init__(self):
        self.converter = BaseConverter()
        self.history = []   # oldest first

    def show_menu(self):
        print("\n===== NUMBER BASE CONVERTER =====")
        print("1. Convert Decimal to Binary (Base 2)")
        print("2. Convert Decimal to Octal (Base 8)")
        print("3. Convert Decimal to Hexadecimal (Base 16)")
        print("4. View Conversion History")
        print("5. Search Conversion History")
        print("6. Undo / Delete Last Conversion")
        print("7. Exit")

    def read_number(self, prompt):
        """Return a non-negative integer, or None after printing an error."""
        text = input(prompt).strip()
        if text == "":
            print("Invalid input: Number cannot be empty.")
        elif text.startswith("-"):
            print("Invalid input: Negative numbers are not allowed.")
        elif not (text.isascii() and text.isdigit()):
            print("Invalid input: Enter digits 0-9 only.")
        elif len(text) > self.MAX_DIGITS:
            print(f"Invalid input: Maximum {self.MAX_DIGITS} digits allowed.")
        else:
            return int(text)
        return None

    def format_entry(self, entry):
        return f"{entry['number']} (Decimal) = {entry['result']} ({entry['name']})"

    def convert_number(self, base, name):
        number = self.read_number("Enter a non-negative decimal integer: ")
        if number is None:
            return
        entry = {"number": number, "name": name,
                 "result": self.converter.convert(number, base)}
        self.history.append(entry)
        print("Result:", self.format_entry(entry))

    def view_history(self):
        if not self.history:
            print("History is empty.")
            return
        for count, entry in enumerate(self.history, start=1):
            print(f"{count}. {self.format_entry(entry)}")

    def search_history(self):
        if not self.history:
            print("History is empty. Nothing to search.")
            return
        number = self.read_number("Enter the decimal number to search: ")
        if number is None:
            return
        matches = [e for e in self.history if e["number"] == number]
        if not matches:
            print("No conversion found for", number)
        for entry in matches:
            print(self.format_entry(entry))

    def undo_last(self):
        if not self.history:
            print("History is empty. Nothing to delete.")
            return
        print("Deleted:", self.format_entry(self.history.pop()))

    def run(self):
        actions = {"4": self.view_history, "5": self.search_history,
                   "6": self.undo_last}
        while True:
            self.show_menu()
            choice = input("Enter your choice: ").strip()
            if choice == "7":
                print("Thank you for using Number Base Converter.")
                break
            if choice in self.BASES:
                self.convert_number(*self.BASES[choice])
            elif choice in actions:
                actions[choice]()
            else:
                print("Invalid choice. Please enter a number from 1 to 7.")


def main():
    try:
        ConverterApp().run()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
