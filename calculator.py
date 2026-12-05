"""
Interactive Calculator & Unit Converter
----------------------------------------
A beginner-friendly command-line program that shows how functions,
conditionals, loops, and user input work together.

Run it with:  python3 calculator.py
"""


# ---------------------------------------------------------------
# 1. BASIC ARITHMETIC
# ---------------------------------------------------------------

def calculate(first: float, second: float, operator: str) -> float:
    """
    Perform a basic arithmetic operation on two numbers.

    Returns the result, or raises ZeroDivisionError if the
    user tries to divide by zero (caught by the caller).
    """
    if operator == "+":
        return first + second
    elif operator == "-":
        return first - second
    elif operator == "*":
        return first * second
    elif operator == "/":
        if second == 0:
            raise ZeroDivisionError
        return first / second


def run_calculator() -> None:
    """Ask for two numbers and an operator, then show the result."""
    first = ask_for_number("Enter the first number: ")
    second = ask_for_number("Enter the second number: ")

    # Keep asking until the user picks a valid operator.
    while True:
        operator = input("Choose an operation (+, -, *, /): ").strip()
        if operator in ("+", "-", "*", "/"):
            break
        print("Invalid operation. Please type one of: + - * /")

    try:
        result = calculate(first, second, operator)
        print(f"\nResult: {first} {operator} {second} = {result}\n")
    except ZeroDivisionError:
        # Graceful handling instead of crashing the program.
        print("\nOops! Division by zero is not allowed. Try again.\n")


# ---------------------------------------------------------------
# 2. UNIT CONVERSION (distance & temperature)
# ---------------------------------------------------------------

# Conversion factors as constants: easy to find and update later.
KM_TO_MILES = 0.621371
MILES_TO_KM = 1.609344


def run_distance_converter() -> None:
    """Convert between kilometers and miles."""
    print("\n  1) Kilometers to Miles")
    print("  2) Miles to Kilometers")

    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        km = ask_for_number("Enter distance in kilometers: ")
        print(f"{km} km = {km * KM_TO_MILES:.2f} miles\n")
    elif choice == "2":
        miles = ask_for_number("Enter distance in miles: ")
        print(f"{miles} miles = {miles * MILES_TO_KM:.2f} km\n")
    else:
        print("Invalid choice. Please pick 1 or 2.\n")


def run_temperature_converter() -> None:
    """Convert between Celsius and Fahrenheit."""
    print("\n  1) Celsius to Fahrenheit")
    print("  2) Fahrenheit to Celsius")

    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        celsius = ask_for_number("Enter temperature in Celsius: ")
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"{celsius}°C = {fahrenheit:.2f}°F\n")
    elif choice == "2":
        fahrenheit = ask_for_number("Enter temperature in Fahrenheit: ")
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"{fahrenheit}°F = {celsius:.2f}°C\n")
    else:
        print("Invalid choice. Please pick 1 or 2.\n")


# ---------------------------------------------------------------
# 3. CURRENCY CONVERSION
# ---------------------------------------------------------------

# Predefined exchange rates (relative to 1 USD).
# Update these values anytime; the rest of the code stays the same.
EXCHANGE_RATES = {
    "USD": 1.0,
    "INR": 83.20,
    "EUR": 0.92,
}


def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    """
    Convert an amount from one currency to another.

    The trick: first convert to USD (the base currency),
    then from USD into the target currency.
    """
    amount_in_usd = amount / EXCHANGE_RATES[from_currency]
    return amount_in_usd * EXCHANGE_RATES[to_currency]


def run_currency_converter() -> None:
    """Ask for an amount and two currencies, then show the conversion."""
    valid_codes = ", ".join(EXCHANGE_RATES)

    # Keep asking until the user types a valid currency code.
    while True:
        from_currency = input(f"Convert from {valid_codes}: ").strip().upper()
        if from_currency in EXCHANGE_RATES:
            break
        print(f"Unknown currency '{from_currency}'. Try again.")

    while True:
        to_currency = input(f"Convert to {valid_codes}: ").strip().upper()
        if to_currency in EXCHANGE_RATES:
            break
        print(f"Unknown currency '{to_currency}'. Try again.")

    amount = ask_for_number(f"Enter amount in {from_currency}: ")
    result = convert_currency(amount, from_currency, to_currency)
    print(f"\n{amount:,.2f} {from_currency} = {result:,.2f} {to_currency}\n")


# ---------------------------------------------------------------
# 4. SHARED INPUT HELPERS
# ---------------------------------------------------------------

def ask_for_number(prompt: str) -> float:
    """
    Keep asking the user for a number until they enter a valid one.

    This is the key input-validation pattern:
    an infinite 'while True' loop combined with try/except.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number. Please try again.")


# ---------------------------------------------------------------
# 5. MAIN MENU LOOP
# ---------------------------------------------------------------

def show_menu() -> None:
    """Display the available options."""
    print("\n==============================")
    print(" Interactive Calculator & Unit Converter")
    print("==============================")
    print("  1) Basic Arithmetic")
    print("  2) Distance Conversion (km <-> miles)")
    print("  3) Temperature Conversion (C <-> F)")
    print("  4) Currency Conversion (USD, INR, EUR)")
    print("  5) Exit")
    print("==============================")


def main() -> None:
    """Run the interactive menu until the user chooses to exit."""
    running = True

    while running:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_distance_converter()
        elif choice == "3":
            run_temperature_converter()
        elif choice == "4":
            run_currency_converter()
        elif choice == "5":
            print("Goodbye! Thanks for using the calculator.")
            running = False  # Setting this to False ends the while loop.
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# This special check means: only run main() when this file is
# executed directly (python3 calculator.py), not when imported.
if __name__ == "__main__":
    main()
