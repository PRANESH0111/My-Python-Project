arr = [10, 300000000000, 5, 150, 45000000000000000000000, 25, 2000000]
big = arr[0]
for i in range(len(arr) - 1):
    if big < arr[i+1]:
        big = arr[i+1]
print(big)