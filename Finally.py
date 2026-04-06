# Use finally if you want to close the file, finally runs always despite success/failure
f = None
try:
    f = open("get name and age1.py")
    data = f.read()
except FileNotFoundError:
    print("Error: File Not Found")
finally:
    print("Closing the file if opened")
    if f:
        f.close()

# A Method = Function attached to an object

# try:
#     num = 2/0
# except Exception as e:
#     print(e)
# else:
#     print("try executed successfully")
# finally:
#     print("Execution success")