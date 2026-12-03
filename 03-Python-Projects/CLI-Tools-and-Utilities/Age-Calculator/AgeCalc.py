print("Calculate Your Age:-")
Name = input("Enter Your Name: ")
YOB = int(input("What is your birth Year: "))
Year = int(input("Which Year is going on now: "))
Birth = input(f"Has your birthday come in {Year} (Yes/No): ")

if Birth.lower() == "yes":
    Age = Year - YOB
else:
    Age = Year - YOB - 1

print("SO, It concludes that: ")
print("Your name is", Name, "And Your Age according to the relevant information is", str(Age), ".")
