def f(x):
    return x**3 - x - 2

a = float(input("Enter 1st point: "))
b = float(input("Enter 2nd point: "))
n = int(input("Enter number of iterations: "))

if f(a) * f(b) >= 0:
    print("Invalid interval")
else:
    c = a
    for i in range(n):
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    print("Root =", round(c, 6))