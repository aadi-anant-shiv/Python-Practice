Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list - change value - slicing - empty value -  basics of loops in lists -  insertion & deletion - copying with & without function -
>>> god = ["Sitaram", "mahadev", "Kanhaiya", "bramha", "vishnu", "SitaramDas"]
>>> god[1] = "Umapati"
>>> print(god)
['Sitaram', 'Umapati', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas']
>>> print(god[2 : 2])
[]
>>> 
>>> god.append("Maa Saraswati")
>>> print(god)
['Sitaram', 'Umapati', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
>>> 
>>> god.insert(2, "RadheKrishn")
>>> print(god)
['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
>>> print(god.insert(0, "Premanand Ji Maharaj"))
None
>>> print(god)
['Premanand Ji Maharaj', 'Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
>>> #upar none isiliye likha h q ki insert, append, remove ye sb km krte h pr return kuchh nhi krte. tbhi print me none aya h
>>> god.remove("Premanand Ji Maharaj")
>>> print(god)
['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
>>> god.remove[6]
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    god.remove[6]
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> 
>>> print(god)
['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
>>> god[6 : 6] = ""
>>> print(god)
['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
god[6 : 6] = [" "]
print(god)
['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', ' ', 'SitaramDas', 'Maa Saraswati']

god = ["Sitaram", "mahadev", "Kanhaiya", "bramha", "vishnu", "SitaramDas"]

print(god.pop())
SitaramDas
print(god)
['Sitaram', 'mahadev', 'Kanhaiya', 'bramha', 'vishnu']

for i in god:
        print(i)

Sitaram
mahadev
Kanhaiya
bramha
vishnu

#List Comprehension
#it is basically a technique to implement a loop in a single line
#ex : write the cube of numbers from 11 to 21

print(x***3 for x in range(11, 22))
SyntaxError: invalid syntax
x***3 for x in range(11, 22):
    
SyntaxError: invalid syntax
cube = [x***3 for i in range(11, 22)]
SyntaxError: invalid syntax
cube = [x**3 for i in range(11, 22)]
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    cube = [x**3 for i in range(11, 22)]
NameError: name 'x' is not defined
cube = [x**3 for x in range(11, 22)]
print(cube)
[1331, 1728, 2197, 2744, 3375, 4096, 4913, 5832, 6859, 8000, 9261]


#Completely forge to mention one more way of removing element in list
god = ['Sitaram', 'Umapati', 'RadheKrishn', 'Kanhaiya', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
god[2 : 4] = []
print(god)
['Sitaram', 'Umapati', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']


new_world = god.copy()
print(new_world)
['Sitaram', 'Umapati', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
new_world.append("Bajrang Bali")
print(god)
['Sitaram', 'Umapati', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati']
print(new_world)
['Sitaram', 'Umapati', 'bramha', 'vishnu', 'SitaramDas', 'Maa Saraswati', 'Bajrang Bali']
