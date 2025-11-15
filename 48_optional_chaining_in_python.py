'''
Optional chaning : it is a feature help to safely access deep properties of an object without giving error if someone 
missing
'''
# a student dictionary with some deep properties 
student = {
    "name": "Rahil",
    "marks": {
        "math": 95,
        "science": 80
    }
}
print(type(student))
print(type(student["name"]))
print(type(student["marks"]))
# Equivalent of optional chaining using get():
print(student.get("marks", {}).get("math"))     # 95
print(student.get("marks", {}).get("science"))  # 80
# here profile and age are missig but it retun none
print(student.get("profile", {}).get("age"))    # None




