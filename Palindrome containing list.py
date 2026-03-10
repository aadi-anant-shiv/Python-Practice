list1  = [1, 2, 1]
list2 = [1, 2, 3]
list3 = ["a", "b", "c", "d"]
list4 = ["a", "b", "b", "a"]

copy_list1 = list3.copy()
copy_list1.reverse()

if(copy_list1 == list3):
    print("palindrome")
else:
    print("Not Palindrome")