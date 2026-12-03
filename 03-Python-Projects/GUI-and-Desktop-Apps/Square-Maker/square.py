
while True:
    rows = int(input("Number of rows: "))
    colums = int(input("Number of columns: "))
    symbols = input("What symbol to use: ")

    for i in range(rows):
        for j in range(colums):
            print(symbols, end="")
        print()