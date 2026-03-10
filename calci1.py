a = float(input("pehla number bta: "))
b = float(input("dusra bta: "))

op = int(input("Option bta (1, 2, 3, 4): "))

match op:
    case 1:
        print("Result =", a + b)
    case 2:
        print("Result =", a - b)
    case 3:
        print("Result =", a * b)
    case 4:
        if b != 0:
            print("Result =", a / b)
        else:
            print("zero nhi rkhna h bhai")
    case _:
        print("valid ni h")
