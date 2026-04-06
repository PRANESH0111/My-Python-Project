# try:
#     num = 10/0
# except:
#     print("Error")

# try:
#     num = 10/0
# except Exception as e:
#     print(e)

# try:
#     num = int("abc0")
# except ValueError:
#     print("Value Error: Invalid Conversion")

# try:
#     num = int("abc")
# except Exception as e:
#     print(e)

# try:
#     num = 10/0
# except ValueError:
#     print("Value Error")
# except ZeroDivisionError:
#     print("Zero Division Error")

# try:
#     num = int("num")
# except ValueError as e:
#     print(e)

# try:
#     num = int("num")
# except Exception as e:
#         print(e)

# try:
#     num = 10/1
# except (ValueError, ZeroDivisionError):
#     print("Value Error/Zero Division Error")
# else:
#     print("Success")
# finally:
#     print("Program executed")

try:
    num = 10/0
except Exception as e:
    print("Type:", type(e))
    print("Error Message:", e)
    
   