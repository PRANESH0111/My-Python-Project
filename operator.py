
# # Python doesn't has ++. --, and ?=(instead uses ternary)

# # Membership operator
# num = [1, 2, 3]
# if 2 in num:
#     print("2 is in num")
# if 5 not in num:
#     print("5 is not in num")
# if 3 not in num:
#     print("actually 3 is in num, wrong")
# if 3 in num:
#     print("3 is in num")

# #Membership operator
# fruits = ["apple", "mango", "grapes", "banana"]
# if "pineapple" in fruits:
#     print("pineapple is not there in the list")
# if "mango" not in fruits:
#     print("mango in the list")


# #Identity operator
# a = [1, 2, 3]
# b = a
# print(a is b)    # True
# print(a is not b)  # False


# #Arithmetic Operator 
# # Note: a * b normal multiplacation,  a ** b = a power b a = 2 b = 3 means 2 cube = 8


# # Floor Division / Arithmetic operator
# # x = 10
# # y = 3
# # print("Floor Division:", x // y)  # Floor Division
# # print("Normal Division", x / y)   # Division

# # # Logical operator - and or not
# # x = True
# # y = False
# # if x or y:
# #     print("or")
# # if x and y:
# #     print("and")
# # if not y:
# #     print("not y")
# # if not x:
# #     print("not x")

# Walrus operator - Assigning and using in same line
if(num := 5) > 3:
    print(num, "is greater")

# Ternary Operator
x = 29
result = "Even" if x%2 == 0 else "odd"
print(result)
#1 liner instead the below
if (x%2 == 0):
    print("even")
else:
    print("odd")



