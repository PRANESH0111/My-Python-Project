num = int(input("Enter a number"))
if num == 1 or num == 0:
    print(num, "is not a prime number")
else:
    count = 0
    temp = 1
    while num >= temp:
        if num % temp == 0:
            count += 1
        temp += 1
    if count == 2:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")