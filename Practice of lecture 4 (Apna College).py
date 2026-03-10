# # Dictionaries in python are mutable
# info = {
#     "name" : "Ravi",
#     "age" : 19,
#     "subject" : "coding",
#     "college" : "AIMT",
#     "num" : 62994.52158,
#     "marks" : [70, 80, 90],
#     6299.4 : 5215.8,
# }
# print(info)
# print(info["name"])
# print(info("name"))
# # see the difference



# # changing an element 
# info = {
#     "name" : "Ravi",
#     "age" : 19,
#     "subject" : "coding",
#     "college" : "AIMT",
#     "num" : 62994.52158,
#     "marks" : [70, 80, 90],
#     6299.4 : 5215.8,
# }
# info["marks"] = 100
# print(info)



# # Adding an element
# info = {
#     "name" : "Ravi",
#     "age" : 19,
#     "subject" : "coding",
#     "college" : "AIMT",
#     "num" : 62994.52158,
#     "marks" : [70, 80, 90],
#     6299.4 : 5215.8,
# }
# info["country"] = "India"
# print(info)


# # Creating a null dict
# null_dict = {}


# # Adding an element to null dict
# null_dict = {}
# null_dict["name"] = "Ravi"
# print(null_dict)

# Creating a nested dictionary
info = {
    "name" : "Ravi",
    "age" : 19,
    "subject" : {
            "math" : 99 ,
            "phy" : 99,
            "chemi" : 99
    },
    "college" : "AIMT",
    "num" : 62994.52158,
    "marks" : [70, 80, 90],
    6299.4 : 5215.8,
}
print(info["subject"])
print(info["subject"]["chemi"])