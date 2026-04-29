from logic import SimpleCalculator

calc_app = SimpleCalculator()

while True:
    print("\n--- Simple App Calculator ---")
    print("1. Addition | 2. Subtraction | 3. Multiplication | 4. Division")
    choice = input("Choose an operation (1-4): ")

    if choice in ['1', '2', '3', '4']:
        n1 = my_calc.get_number("First Number: ")
        n2 = my_calc.get_number("Second Number: ")

