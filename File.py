
# f = open("hello", "r")
# data = f.read()
# print(data)
# f.close

# #Append
# f = open("class.py", "a")
# f.write("Welcome to my new version\n")
# f.close()

#Append using with
with open("new_file.py", "w") as f:
    f.write("I want to become an Python")

with open("new_file.py", "r") as f:
    data = f.read()
    print(data)
    
with open("new_file.py", "a") as f:
    f.write("Expert\n")

# #Read
# f = open("class.py", "r")
# print(f.read())
# f.close()