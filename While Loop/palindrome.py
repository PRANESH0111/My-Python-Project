num = int(input("Enter a number:"))
temp1 = 0
pal = num

while pal > 0:
    temp2 = pal % 10
    temp1 = temp1 * 10 + temp2
    pal = pal // 10

if num == temp1:
    print("Entered number is a palindrome")
else:   
    print("Entered number is not a palindrome")
