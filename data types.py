name = "Pranesh"          # string
age = 20                 # int
height = 5.8             # float
is_student = True        # boolean
nothing = None           # none

# list (allows duplicates, change/assign a new value)
hobbies = ["coding", "music", "coding"]    # list

# set (no duplicates), changeable(mutable)
skills = {"python", "c", "python"}         # Set

# tuple (cannot change/assign value marks[0] = 100), allows duplicates
mark = (80, 90, 85)                       # Tuple

# dictionary (key-value)
person = {                                 # Dictionary
    "name": name,
    "age": age
}

# output
print("Name:", person["name"])
print("Age:", person["age"])
print("Height:", height)
print("Student:", is_student)

# condition
if age >= 18:                             # If else Condition
    print("Adult")
else:
    print("Minor")

# loop through list
print("Hobbies:")               
for hobby in hobbies:                     # For Loop
    print(hobby)

# loop through set
print("Skills:")
for skill in skills:
    print(skill)

# using tuple
print("Marks:")
for m in mark:
    print(m)
    