import time
print("Calculate Percentage of your marks in exam:- ")
time.sleep(1)


num1 = int(input("Enter Your Marks in English: "))
num2 = int(input("Enter Your Marks in Science: "))
num3 = int(input("Enter Your Marks in SST: "))
num4 = int(input("Enter Your Marks in Maths: "))
num5 = int(input("Enter Your Marks in Hindi: "))
num6 = int(input("Enter Your Marks in Sanskrit: "))
num7 = int(input("Enter Your Marks in Computer: "))


Total = int(175)


percentage = ((int(num1)+int(num2)+int(num3)+int(num4)+int(num5)+int(num6)+int(num7))/int(Total)*100)


print("The percentage is = ", percentage, "%")