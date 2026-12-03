#WAP to calculate compound interest

# A = P x (1 + R / 100)^T

while True:
    pr = 0
    time = 0
    rate = 0

    while pr <= 0:
        pr = float(input("\n\nEnter the principle amount: "))
        if pr <= 0:
            print("Principal cannot be less than or equal to zero!")

    while rate <= 0:
        rate = float(input("Enter the interest rate: "))
        if rate <= 0:
            print("Interest rate cannot be less than or equal to zero!")

    while time <= 0:
        time = int(input("Enter the time in years: "))
        if time <= 0:
            print("Time cannot be less than or equal to zero!")

    Total = pr * pow((1 + rate / 100), time)

    print(f"Your total balance after {time} year/s will be: ₹{Total}")

    again = input("Do you want to calculate again(Y/N): ").lower()
    if 'y' in again:
        pr = 0
        time = 0
        rate = 0
    else: 
        break 