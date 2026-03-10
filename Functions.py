#A. Return square using function
#A1
def sq_num(n):
    print('Square of', n, '=', n*n)     #func me hi print kra de rhe h.
    return      #this will return 'None'.

n = float(input('Enter an integer : '))
sq_num(n)

#A2
def sq_num(n):
    return n*n      #value return krke store krke fir print.

n = float(input('Enter an integer : '))
result = sq_num(n)
print('Square of', n, '=', result)




#B. Create that function that takes two numbers as parameters nd return their sum.
def result(n1, n2):
    return n1 + n2

n1 = float(input('Pehla number bataiye : '))
n2 = float(input('Dusra number bataiye : '))
print('Sum of', n1,'&', n2, '=', result(n1, n2))




#C. Create a func that returns area nd circumference of circle with r given.
#C1.
def calculated_result(r):
    print('Circumference =', (2*3.14*r))
    print('Area =', (3.14*r*r))
        #upar me print k jagah agar return likhte to
        #pehla return line execute hoke function se baahar chala jata
        #which means that 'return' is used to stop the function execution
    return

r = float(input('Enter the radius of the circle : '))
calculated_result(r)


#C2
import math
def result(r):
    area = math.pi*r*r
    circumference = 2*math.pi*r
    return area, circumference      

r = float(input('Enter the given radius : '))

result1, result2 = result(r)
print('Area =', round(result1, 3), 'Circumference =', round(result2, 3))




#D. Default Parameter Function
    #Write a function that greets a user.
    #if no name is provided, it should greet with a default name.
def func1(name = 'User'):       #if no value is given by user, it allocates the value 'user' automatically
    print('Hello,', name, '!')
    return

name = input('Enter your name : ')
func1(name)




#E. Write a function that take variable no of arguments nd return their sum.
def result(*args):      #* is used to accept multiple value
    return sum(args)

print(result(1, 2, 3, 4, 5, 6, 77, 8, 9))




#F. Create a function that accepts any number of keyword arguments nd prints them in the format (key : value)
def god(**kwargs):
    for key, value in kwargs.items():
        print(key, ':', value)
    print()

god(name = 'Sitaram', home = 'Ayodhya', character = 'Idealistic', Wife = 'Ma Sita')
god(name = 'Mahadev', home = 'Kailash', Better_half = 'Ma Parvati')
god(name = 'Vishnu', home = 'Vaikunth', character = 'Creator')      #Func-call yahi se ho rha h-calling time hi value assign ho gyi.

        #** → breaks dictionary into key nd value
        #kwargs → normal variable name
        #**kwargs → jitne key, value aye h sbko ek dictionary me daal do named 'kwargs'
        #kwargs.items() → dictionary se value nikaalne k liye.  .items sirf dict me lgte h or 'god' func ka naam h isiliye god.items nhi likha h
        



#G. Return even numbers till given limit using YIELD
def numbers(n):
    for i in range(0, n+1, 2):
        yield(i)
    return

n = int(input('number btaiye : '))
for i in numbers(n):
    print(i)




#H. Calculate factorial of no using recursive function
def fact_num(n):
    if (n==1) or (n==0) :       #base condition
        return 1
    else:
        return (n * fact_num(n-1))

n = int(input('number btaiye : '))
print(fact_num(n))




def f1(n):
    def f2(m):
        return n**m
    return f2(2)
    
print(f1(5))




def f1(n):
    def f2(m):
        return n**m
    return f2

x = f1(5)
y = f1(2)
z = f1(3)

print(x)
print(y)
print(z)