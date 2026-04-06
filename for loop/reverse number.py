
num = int(input("Enter a number"))
rev = 0
for i in range(len(str(num))):
    mod = num % 10
    rev = rev * 10 + mod 
    num = num // 10
print("Reverse is:", rev)
