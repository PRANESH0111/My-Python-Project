string = "hello world"
count = 0
for char in string:
    if char in "aeiou":  #Check if the char is present inside the string "aeiou"
      count += 1
print(count)