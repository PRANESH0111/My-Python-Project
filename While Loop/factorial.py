num = int(input("Enter a number:"))
temp = num
fact = 1
while num:
    fact *= num
    num -= 1
print("Factorial of number", temp, "is:", fact)