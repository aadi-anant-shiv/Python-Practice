#ways to get string output
print(repr("Sitaram"))
print(str("Sitaram"))
print("Sitaram")
#sbme print isiliye likh rhe h qki direct likhne pr output nhi aata

f"{'Sitaram'}"
"Sitaram".__repr__()
"Sitaram".__str__()
(format("Sitaram"))


#ways to get integer output
repr(123)
str(123)
f"{123}"

123 .__repr__()
123 .__str__()
format(123)
#-----------------------------


#Getting Binary, Octal, Hexadecimal representations
print(bin(10))        #Binary
print(oct(45))        #Octal
print(hex(200))       #Hexadecimal


#Getting back Decimal from Binary, Octal, Hexadecimal
print(int('0b1010',2))    #From Binary  
print(int('0o55',8))      #From Octal
print(int('0x100',16))    #From Hexadecimal 
#-----------------------------


#Math Module
import math
print(math.trunc(-3.5))     #Gives nearest value toward zero
print(math.floor(-3.5))     #Gives nearest lowest value or closest below no.
print(math.sqrt(16))        #Square Root
print(math.factorial(5))    #Factorial
print(math.gcd(12,15))      #Greatest Common Divisor
print(math.lcm(12,15))      #Least Common Multiple
#-----------------------------


#Random Module
import random
print(random.random())    #Gives no b/w 0 nd 1
print(random.randint(1,100))

listone = ['Sitaram', 'Mahadev', 'Radheshyam', 'Kanhaiya', 'vishnu', 'Maa Saraswati']
print(random.choice(listone))
#------------------------------


#Few Set & Bitwise operations
setone = {1, 2, 3, 4, 5, 6, 7}
print(setone & {1, 4, 7})       #this is intersection {BITWISE AND}
print(setone | {8, 9, 10})      #this is union using {BITWISE OR}