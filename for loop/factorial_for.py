num = int(input("Enter a number"))

## Method 1
fact = 1
for i in range(1, num+1):
    fact *= i

# Method 2 (not precise)
# fact = num
# for i in range(num, 1, -1):
#     fact *= i-1
#     print(fact)

print("Factorial is:", fact)
