Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#adding two tuple - testing condition on membership operator with condition

god1 = ("Sitaram", "Maahdev", "Krishna")
god2 = ("Bramha", "Vishnu", "Naarad")
god = god1 + god2
god
('Sitaram', 'Maahdev', 'Krishna', 'Bramha', 'Vishnu', 'Naarad')
>>> 
>>> if "Sitaram" in god:
...         print("Siyapati Ramchandra ki Jai")
... 
...         
Siyapati Ramchandra ki Jai
>>> KeyboardInterrupt
>>> if sitaram in god:
...         print("Siyapati ramchandra ki jai")
... 
...         
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    if sitaram in god:
NameError: name 'sitaram' is not defined
>>> 
>>> god = ('Sitaram', 'Maahdev', 'Krishna', 'Bramha', 'Vishnu', 'Naarad', 'Sitaram')
>>> god.count('Sitaram')
2
>>> #this conclude that list and tuple can contain duplicate value
>>> #Almost all operations of tuple and list are similar except that tuple is immutable.
>>> 
>>> god = ('Sitaram', 'Maahdev', 'Krishna', 'Bramha', 'Vishnu', 'Naarad', 'Sitaram')
>>> god[1]
'Maahdev'
>>> god[1] = "Mahadev"
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    god[1] = "Mahadev"
TypeError: 'tuple' object does not support item assignment
>>> 
>>> god = ['Sitaram', 'Maahdev', 'Krishna', 'Bramha', 'Vishnu', 'Naarad', 'Sitaram']
>>> god[1] = "Mahadev"
>>> god
['Sitaram', 'Mahadev', 'Krishna', 'Bramha', 'Vishnu', 'Naarad', 'Sitaram']
