n1=int(input("pehla number daal"))
n2=int(input("dusra daal"))

print("swap se pehle ye h", n1, n2)

n1 = n1 + n2
n2 = n1 - n2
n1 = n1 - n2

print("swap k baad ye h", n1, n2)



# ----------------------------------------------------------



n1 = int(input("pehla number daal: "))
n2 = int(input("dusra number daal: "))

print("swap se pehle ye h:", n1, n2)

n1, n2 = n2, n1   # pythonic swap

print("swap k baad ye h:", n1, n2)
