Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dictonaries - accesing keys nd items - creating loop - adding items - pop - delete.
god = {"Sita" : "Ram", "Ma Uma" : "Mahadev", "Ram" : "Hanuman" , "Radha" : "Krishna" }
print(god["Ram"])
Hanuman
print(god.items())
dict_items([('Sita', 'Ram'), ('Ma Uma', 'Mahadev'), ('Ram', 'Hanuman'), ('Radha', 'Krishna')])
print(god.get("Ram"))
Hanuman


god["Sita"] = "Raghuvar"
print(god)
{'Sita': 'Raghuvar', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman', 'Radha': 'Krishna'}


for i in god:
    print(i)

Sita
Ma Uma
Ram
Radha
for key, value in god.items() :
    print(key, value)

    
Sita Raghuvar
Ma Uma Mahadev
Ram Hanuman
Radha Krishna

for key , value in god.items() :
        print(key, ":", value)

        
Sita : Raghuvar
Ma Uma : Mahadev
Ram : Hanuman
Radha : Krishna




god
{'Sita': 'Raghuvar', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman', 'Radha': 'Krishna'}
god.pop()
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    god.pop()
TypeError: pop expected at least 1 argument, got 0
god.pop("Ram")
'Hanuman'
god
{'Sita': 'Raghuvar', 'Ma Uma': 'Mahadev', 'Radha': 'Krishna'}

del god("Radha")
SyntaxError: cannot delete function call
del god["Radha"]
god
{'Sita': 'Raghuvar', 'Ma Uma': 'Mahadev'}


print(len(god))
2

god = {"Sita" : "Ram", "Ma Uma" : "Mahadev", "Ram" : "Hanuman" , "Radha" : "Krishna" }
god.popitem()
('Radha', 'Krishna')
print(god)
{'Sita': 'Ram', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman'}


#adding an item
god["Radhey"] = "Radhe"
print(god)
{'Sita': 'Ram', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman', 'Radhey': 'Radhe'}

god["mahadev"] = "mahadev"
print(god)
{'Sita': 'Ram', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman', 'Radhey': 'Radhe', 'mahadev': 'mahadev'}

del god["Radha"]
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    del god["Radha"]
KeyError: 'Radha'

del god["Radhey"]
god
{'Sita': 'Ram', 'Ma Uma': 'Mahadev', 'Ram': 'Hanuman', 'mahadev': 'mahadev'}


#adding another dict inside a dict
student_list = {
    "Ravi" : {"age" : "20", "branch" : "CSE"},
...     "Ram" : {"age" : "21", "branch" : "ayodhya"} }
>>> student_list
{'Ravi': {'age': '20', 'branch': 'CSE'}, 'Ram': {'age': '21', 'branch': 'ayodhya'}}
>>> stident_list["Ram"]
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    stident_list["Ram"]
NameError: name 'stident_list' is not defined. Did you mean: 'student_list'?
>>> student_list["Ram"]
{'age': '21', 'branch': 'ayodhya'}
>>> 
>>> student_list["ram"] ["branch"]
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    student_list["ram"] ["branch"]
KeyError: 'ram'
>>> student_list["Ram"] ["branch"]
'ayodhya'
>>> 
>>> check = {key1"
...          
SyntaxError: unterminated string literal (detected at line 1)
>>> check = {'key1' : 12}
...          
>>> check
...          
{'key1': 12}
>>>  check2 = {'key2" : 21}
...            
SyntaxError: unexpected indent
>>> check2 = {'key2" : 21}
...           
SyntaxError: unterminated string literal (detected at line 1)
>>> 
