# Conversion factors stored in one place
KM_TO_MILES_FACTOR = 0.621371
CELSIUS_TO_FAHRENHEIT_SCALE = 9 / 5
CELSIUS_TO_FAHRENHEIT_OFFSET = 32


def add_numbers(first_number: float, second_number: float) -> float:
    return first_number + second_number


def subtract_numbers(first_number: float, second_number: float) -> float:
    return first_number - second_number


def multiply_numbers(first_number: float, second_number: float) -> float:
    return first_number * second_number


def divide_numbers(first_number: float, second_number: float) -> float | None:
    if second_number == 0:
        return None
    return first_number / second_number


def convert_km_to_miles(kilometers: float) -> float:
    return kilometers * KM_TO_MILES_FACTOR


def convert_celsius_to_fahrenheit(celsius: float) -> float:
    return (celsius * CELSIUS_TO_FAHRENHEIT_SCALE) + CELSIUS_TO_FAHRENHEIT_OFFSET


def prompt_for_float(prompt_message: str) -> float:
    while True:
        user_input = input(prompt_message).strip()
        if not user_input:
            print("Input cannot be empty. Please enter a number.")
            continue
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def prompt_for_menu_choice() -> str:
    valid_choices = {"1", "2", "3", "4", "5", "6", "q"}
    while True:
        print("\n--- Interactive Calculator & Unit Converter ---")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Convert km to miles")
        print("6. Convert Celsius to Fahrenheit")
        print("Q. Quit")

        choice = input("Choose an option: ").strip().lower()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please select 1–6 or Q.")


def handle_arithmetic(choice: str) -> None:
    first_number = prompt_for_float("Enter the first number: ")
    second_number = prompt_for_float("Enter the second number: ")

    if choice == "1":
        result = add_numbers(first_number, second_number)
        print(f"Result: {first_number} + {second_number} = {result:.4f}")
    elif choice == "2":
        result = subtract_numbers(first_number, second_number)
        print(f"Result: {first_number} - {second_number} = {result:.4f}")
    elif choice == "3":
        result = multiply_numbers(first_number, second_number)
        print(f"Result: {first_number} * {second_number} = {result:.4f}")
    elif choice == "4":
        result = divide_numbers(first_number, second_number)
        if result is None:
            print("Error: Cannot divide by zero.")
        else:
            print(f"Result: {first_number} / {second_number} = {result:.4f}")


def handle_conversion(choice: str) -> None:
    if choice == "5":
        kilometers = prompt_for_float("Enter distance in kilometers: ")
        miles = convert_km_to_miles(kilometers)
        print(f"{kilometers} km = {miles:.4f} miles")
    elif choice == "6":
        celsius = prompt_for_float("Enter temperature in Celsius: ")
        fahrenheit = convert_celsius_to_fahrenheit(celsius)
        print(f"{celsius} °C = {fahrenheit:.2f} °F")


def run_calculator() -> None:
    while True:
        choice = prompt_for_menu_choice()
        if choice == "q":
            print("Goodbye!")
            break
        if choice in {"1", "2", "3", "4"}:
            handle_arithmetic(choice)
        elif choice in {"5", "6"}:
            handle_conversion(choice)


if __name__ == "__main__":
    run_calculator()
