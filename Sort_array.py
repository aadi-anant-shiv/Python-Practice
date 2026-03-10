num = list(map(int, input("Enter numbers (seperated by spaces) : ").split()))
                    #map(kya convert karna hai , kahan se data aa rha hai)
print(num)
sorted_array = sorted(set(num))
print(True) if sorted_array == num else print(False)



num = [1, 2, 33, 4, 5, 6, 7, 8, 9, 99, 0]
print(num)
sorted_array = sorted(set(num))
print(True) if sorted_array == num else print(False)
