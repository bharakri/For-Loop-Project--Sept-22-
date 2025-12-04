number = int(input("Enter a number: "))
n = int(input("Enter the max power you want to raise the number to: "))

for i in range(1,n+1):
    print(f"The value of {number} when raised to the power {i} is {number**i}")


