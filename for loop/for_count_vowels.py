str = "PranEsh is from Ooty"
count = 0
for char in str:
    print(char)
    if char in "aeiouAEIOU":
        count += 1
print("Total vowles present in the string:",count)



