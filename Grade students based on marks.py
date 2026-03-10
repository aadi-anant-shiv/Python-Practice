i = float(input("Enter your marks : "))
if(i >= 90):
    print("Grade = \"A\"")
elif(90 > i >= 80):
    print('Grade = "b"')
elif(80> i >= 70):
    print('Grade = "C"')
else:
    print ('Grade = "D"')


# ----------------------------------------------------------------------


i = float(input("Enter students marks : "))
if(i >= 90):
   Grade = "A"
elif(i >= 80 and i < 90):
    Grade = "B"
elif(i >= 70 and i < 80):
    Grade = "C"
else:
    Grade = "D"

print("Grade of the student ->", Grade )