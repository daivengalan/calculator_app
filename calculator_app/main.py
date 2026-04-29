from calculator_logic import SimpleCalculator

my_calc= SimpleCalculator()

while True:
    print("\n--- Simple App Calculator ---")
    print("1. Addition | 2. Subtraction | 3. Multiplication | 4. Division")
    choice = input("Choose an operation (1-4): ")

    if choice in ['1', '2', '3', '4']:
        n1 = my_calc.get_number("First Number: ")
        n2 = my_calc.get_number("Second Number: ")

        if choice == '1':
            print("Result:", my_calc.add(n1, n2))
        elif choice == '2':
            print("Result:", my_calc.subtract(n1, n2))
        elif choice == '3':
            print("Result:", my_calc.multiply(n1, n2))
        elif choice == '4':
            print("Result:", my_calc.divide(n1, n2))
            

