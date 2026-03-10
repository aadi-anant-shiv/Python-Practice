n = int(input('Enter the number : '))

for i in range(n):
    for j in range(n):
        print('*', end = ' ')
    print()


for i in range(n):
    for j in range (i+1):
        print('*', end = ' ')
    print()


for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()


for i in range(1, n+1):
    for j in range(i):
        print(i, end=' ')
    print()


for i in range(n, 0, -1):
    for j in range(i):
        print('*', end = ' ')
    print()


for i in range(1, n+1):
    for j in range(n-i+1, 0, -1):
        print(j, end=' ')
    print()


for i in range(n):
    for s in range(n-i-1):
        print(' ', end=' ')

    for j in range(2*i+1):
        print('*', end=' ')
    
    print()


for i in range(n):
    for s in range(i):
        print(' ', end=' ')
    
    for j in range(2*(n-i)-1):
        print('*', end=' ')

    print()