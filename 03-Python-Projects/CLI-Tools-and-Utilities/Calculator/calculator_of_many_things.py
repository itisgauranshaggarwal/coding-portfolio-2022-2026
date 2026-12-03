while True:
    command = input("Do you want to start calculating?: ").lower() 
    if command == "yes" or 'yes' in command:
        calculator_type = input("Which Calculator do you want\n (1. Measurement, 2. Standard, 3. Currency, 4. Time): ").lower()
        
        if calculator_type == "1" or calculator_type == 'measurement':
            unit_1 = input("From: (meter, kilometer, feet, centimeter, yards): ").lower()
            unit_2 = input("To: (kilometer, meter, feet, centimeter, yards): ").lower()
            value = int(input("Enter the value: "))
            
            if unit_1 == "kilometer" and unit_2 == "meter":
                print(value * 1000)
            elif unit_1 == "kilometer" and unit_2 == "yards":
                print(value*1093.6132983)
            elif unit_1 == "kilometer" and unit_2 == "feet":
                print(value*3280.839895)
            elif unit_1 == "kilometer" and unit_2 == "centimeter":
                print(value*100000)

            elif unit_1 == "meter" and unit_2 == "kilometer":
                print(value/1000)
            elif unit_1 == "meter" and unit_2 == "centimeter":
                print(value*100)
            elif unit_1 == "meter" and unit_2 == "yards":
                print(value*1.0936132983)
            elif unit_1 == "meter" and unit_2 == "feet":
                print(value*3.280839895)

            elif unit_1 == "centimeter" and unit_2 == "feet":
                print(value*0.032808399)
            elif unit_1 == "centimeter" and unit_2 == "kilometer":
                print(value*0.00001)
            elif unit_1 == "centimeter" and unit_2 == "yards":
                print(value*0.010936133)
            elif unit_1 == "centimeter" and unit_2 == "meter":
                print(value*0.01)

            elif unit_1 == "yards" and unit_2 == "feet":
                print(value*3)
            elif unit_1 == "yards" and unit_2 == "kilometer":
                print(value*0.0009144)
            elif unit_1 == "yards" and unit_2 == "centimeter":
                print(value*91.44)
            elif unit_1 == "yards" and unit_2 == "meter":
                print(value*0.9144)

            elif unit_1 == "feet" and unit_2 == "yard":
                print(value*0.3333333333)
            elif unit_1 == "feet" and unit_2 == "kilometer":
                print(value*0.0003048)
            elif unit_1 == "feet" and unit_2 == "centimeter":
                print(value*30.48)
            elif unit_1 == "feet" and unit_2 == "meter":
                print(value*0.3048)

        elif calculator_type == "2" or calculator_type == 'standard':
            symbolslist = ["Add", "Subtract", "Multiply", "Divide"]

            num1 = float(input("Enter the 1st Number: "))
            num2 = float(input("Enter the 2nd Number: "))
            
            symbol = input("Enter the operation (Add, Subtract, Multiply, Divide): ").lower()

            if symbol not in symbolslist:
                print("Invalid operation entered. Exiting.")
                break

            if symbol == "add" or '+':
                ans = num1 + num2
                print(num1, " + ", num2, " = ", ans)
            
            elif symbol == "subtract" or '-':
                ans = num1 - num2
                print(num1, " - ", num2, " = ", ans)

            elif symbol == "multiply" or '*':
                ans = num1 * num2
                print(num1, " * ", num2, " = ", ans)

            elif symbol == "divide" or '/':
                if num2 != 0:
                    ans = num1 / num2
                    print(num1, " / ", num2, " = ", ans)
                else:
                    print("Cannot divide by zero!")
            another_calculation = input("Do you want to perform another calculation? (yes/no): ")
            if another_calculation.lower() != "yes":
                print("Exiting the calculator.")
                pass

        elif calculator_type == '3' or calculator_type == 'currency':
            unit_11 = input("From(INR, USD, EUR, KWD): ").upper()
            unit_22 = input("To(INR, USD, EUR, KWD): ").upper()
            value = int(input("Enter the value: "))
            
            if unit_11 == "INR" and unit_22 == "USD":
                print(value * 0.012)
            elif unit_11 == "INR" and unit_22 == "EUR":
                print(value*0.011)
            elif unit_11 == "INR" and unit_22 == "KWD":
                print(value*0.0037)

            elif unit_11 == "USD" and unit_22 == "INR":
                print(value*83.05)
            elif unit_11 == "USD" and unit_22 == "EUR":
                print(value*0.92)
            elif unit_11 == "USD" and unit_22 == "KWD":
                print(value*0.31)

            elif unit_11 == "EUR" and unit_22 == "KWD":
                print(value*0.032808399)
            elif unit_11 == "EUR" and unit_22 == "INR":
                print(value*0.00001)
            elif unit_11 == "EUR" and unit_22 == "USD":
                print(value*0.010)

            elif unit_11 == "KWD" and unit_22 == "INR":
                print(value*269.94)
            elif unit_11 == "KWD" and unit_22 == "USD":
                print(value*3.25)
            elif unit_11 == "KWD" and unit_22 == "EUR":
                print(value*3)

        elif calculator_type == '4' or calculator_type == 'time':
            unit_21 = input("From(sec, min, hour, year): ").upper()
            unit_32 = input("To(sec, min, hour, year): ").upper()
            value = int(input("Enter the value: "))
            
            if unit_21 == "sec" and unit_32 == "min":
                print(value/0.0166667)
            elif unit_21 == "sec" and unit_32 == "hour":
                print(value/0.00027777833333)
            elif unit_21 == "sec" and unit_32 == "year":
                print(value/3.17098)

            elif unit_21 == "min" and unit_32 == "sec":
                print(value*60.00001518)
            elif unit_21 == "min" and unit_32 == "hour":
                print(value/0.016666670883333)
            elif unit_21 == "min" and unit_32 == "year":
                print(value/1.902588000380479249e-6)

            elif unit_21 == "hour" and unit_32 == "year":
                print(value/0.00011415528002282875747)
            elif unit_21 == "hour" and unit_32 == "sec":
                print(value*3600.0009107999276239)
            elif unit_21 == "hour" and unit_32 == "min":
                print(value*60.000015179998790416)

            elif unit_21 == "year" and unit_32 == "sec":
                print(value*31536007.978607363999)
            elif unit_21 == "year" and unit_32 == "min":
                print(value*525600.1329767893767)
            elif unit_21 == "year" and unit_32 == "hour":
                print(value*8760.0022162798231875)

        else:
            print("Invalid calculator type. Please enter a valid option.")

    elif 'n' in command or command == 'no':
        print("Ok, Good Bye, Have a nice day!")
        break
    else:
        print("Didn't understand what you meant. Please try again.")
