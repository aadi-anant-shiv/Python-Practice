#gaadi ayi- chakka check kiya - <= 2 h to pass- >2 h to toll count badha
import sys

n = int(input("How many wheels are there in vehicle? : "))
if n < 2:
    print("MC itna chakka kis gaari me hota h be.")
    sys.exit()

count = 0

def func1(n):
    def func2(n):
        global count
        if n <= 2:
            print("This Vehicle is Tollfree.")
            return
        else :
            count += 1
        return
    return func2

f = func1(n)
f(n)        #func2 call hua

print("The count =", count)