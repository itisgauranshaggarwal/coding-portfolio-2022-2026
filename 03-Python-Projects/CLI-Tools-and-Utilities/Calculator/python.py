def calculator():
    print("Calculator!")
    symbolslist = ["Add", "Subtract", "Multiply", "Divide"]

    while True:
        num1 = float(input("Enter the 1st Number: "))
        num2 = float(input("Enter the 2nd Number: "))
        
        symbol = input("Enter the operation (Add, Subtract, Multiply, Divide): ")

        if symbol not in symbolslist:
            print("Invalid operation entered. Exiting.")
            break

        if symbol == "Add":
            ans = num1 + num2
            print(num1, " + ", num2, " = ", ans)

        elif symbol == "Subtract":
            ans = num1 - num2
            print(num1, " - ", num2, " = ", ans)

        elif symbol == "Multiply":
            ans = num1 * num2
            print(num1, " * ", num2, " = ", ans)

        elif symbol == "Divide":
            if num2 != 0:
                ans = num1 / num2
                print(num1, " / ", num2, " = ", ans)
            else:
                print("Cannot divide by zero!")

        another_calculation = input("Do you want to perform another calculation? (yes/no): ")
        if another_calculation.lower() != "yes":
            print("Exiting the calculator.")
            break

