#Def - Define a function, create a function
def add(a, b):
    return a+b
print(add(2, 3))

#Function using lambda
#lambda arguments: expression    a,b:a+b
add = lambda a,b:a+b
print(add(1,5))

#Filter
num = [1, 2, 3, 4]
print(list(filter(lambda x:x%2==0,num)))

#Map
num = [1, 2, 3, 4]
print(list(map(lambda x:x*2, num)))