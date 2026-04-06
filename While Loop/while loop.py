
#              Note:
# Not all loops have a fixed length
# Some depend on conditions, not sequences
# for loop → “Check every item in this list”
# while loop → “Keep going until something happens”


#waiting for a condtion
num = 10;
while(num != 0):
    num -= 1
    print(num)
    if num == 0:
        print("while loop is going to end")


#When you dont know how many times the user will input
user_input = ""
while user_input != "Exit":
    user_input = input("Enter Exit to Stop")





