#Length
list = [1, 2, 3, 4, 5]
length1 = len(list)
print("Length:",length1)

#Zip
name = ["Pranesh", "Tia"]
marks = [88, 98]
print("Zip:")
for x, y in zip(name, marks):
    print(x, y)

#Append
list = [1,2]
list.append(3)
print("Append:",list)

#Extend
list = [1,2]
list.extend([3, 4, 5])
print("Extend:",list)

#Insert
list = [1,2, 3, 4, 5]
list.insert(2,12345)  # Will insert after 2
print("Insert:",list)

#Remove
list = [1,2, 3, 4, 5]
list.remove(3)
print("Remove:",list)

#Pop
list = [1,2, 3, 4, 5]
list.pop()  #Removes the last
print("Pop:",list)

#Sort -> lst.sort()
list = [1,5,3,6,4]
list.sort()
print("Sort:", list)

