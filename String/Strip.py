str = input("Enter a string")
strip = ""
for ch in str:
    print(ch)
    if ch != ' ':
        strip += ch
print(strip)



