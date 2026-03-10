Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> mantra = "Mahadev Mahadev Mahadev"
>>> mantra[1, 5]
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    mantra[1, 5]
TypeError: string indices must be integers, not 'tuple'
>>> print(mantra[0])
M
>>> print(mantra[1 : 5])
ahad
>>> print(mantra[ : : 2])
MhdvMhdvMhdv
>>> print(mantra[ : : -1])
vedahaM vedahaM vedahaM
>>> print(mantra.upper())
MAHADEV MAHADEV MAHADEV
>>> #replacing, split, convert string into list nd vice versa, find in string-keeping remid of small nd capital, count, playing with place holder, length, printing multiple quotes
>>> god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
>>> print(god.replace("Bajrangbali", "Ramdas"))
Sitaram Mahadev Radhekrishn Ramdas chai
>>> god = "     Sitaram Mahadev Radhekrishn Bajrangbali chai     "
>>> print(god.split())
['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']
>>> 
>>> god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
>>> print(god.split())
['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']
>>> god = ("Sitaram" "Mahadev" "Radhekrishn" "Bajrangbali" "chai")
>>> print(god.split())
['SitaramMahadevRadhekrishnBajrangbalichai']
>>> god = ("Sitaram", "Mahadev", "Radhekrishn", "Bajrangbali", "chai")
>>> print(god.split())
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print(god.split())
AttributeError: 'tuple' object has no attribute 'split'
god = ("Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai")
print(god.split())
['Sitaram,', 'Mahadev,', 'Radhekrishn,', 'Bajrangbali,', 'chai']
print(god.split(", "))     #mtlb ki comma se agle space tk split krna h
['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']


god = "     Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai     "
print(god.strip())
Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai
#ye tb km aati h jb tm kisi website k liye user se input le rhe ho glti se user extra space dabe de


god = ['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']
print("".join(god))
SitaramMahadevRadhekrishnBajrangbalichai
god = ['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']
print(" ".join(god))
Sitaram Mahadev Radhekrishn Bajrangbali chai
god = ['Sitaram', 'Mahadev', 'Radhekrishn', 'Bajrangbali', 'chai']
print(", ".join(god))
Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai



god = ("Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai")
print(find.god(Chai))
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print(find.god(Chai))
NameError: name 'find' is not defined
god = ("Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai")
print(god.find(Chai))
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    print(god.find(Chai))
NameError: name 'Chai' is not defined
god = ("Sitaram, Mahadev, Radhekrishn, Bajrangbali, chai")
print(god.find(chai))
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    print(god.find(chai))
NameError: name 'chai' is not defined
god = ("Sitaram", "Mahadev", "Radhekrishn", "Bajrangbali", "chai")
print(god.find(chai))
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    print(god.find(chai))
AttributeError: 'tuple' object has no attribute 'find'
god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
print(god.find(chai))
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    print(god.find(chai))
NameError: name 'chai' is not defined
god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
print(god.find('chai'))
SyntaxError: multiple statements found while compiling a single statement
god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"print(god.find(chai))
SyntaxError: invalid syntax
god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
print(god.find('chai'))
40


god = "Sitaram Mahadev Radhekrishn Bajrangbali chai"
print(god.count('a'))
9
print(god.len())
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    print(god.len())
AttributeError: 'str' object has no attribute 'len'
print(len(god))
44


baat = "Mahadev ne kaha "Siyavar Ramchandra ki Jai""
SyntaxError: invalid syntax
baat = "Mahadev ne kaha \"Siyavar Ramchandra ki Jai\""
print(baat)
Mahadev ne kaha "Siyavar Ramchandra ki Jai"
baat = "Mahadev ne kaha 'Siyavar Ramchandra ki Jai' "
print(baat)
Mahadev ne kaha 'Siyavar Ramchandra ki Jai' 


no = 3
name = "Mahadev"
print("Sitaram ne {} baar {} kaha")
Sitaram ne {} baar {} kaha
line = "Sitaram ne {} baar {} kaha"
print(line)
Sitaram ne {} baar {} kaha
print(line.format(no, name))
Sitaram ne 3 baar Mahadev kaha

chai = "Ginger Tea"
no = 5
order = "I ordered {} cups of {}"           #these empty curly braces are termed as place holders
print(order.format(no, chai))
I ordered 5 cups of Ginger Tea
