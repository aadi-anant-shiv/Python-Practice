i = float(input("Enter first no : "))
_i = float(input("Enter second no : "))
__i = float(input("Enter third no : "))

if i > _i and i > __i :
    print("First number is greater")

elif i < _i and _i > __i :
    print("Second number is greater : ")

else :
    print("Third number is greater : ")