def f(x):
    return x**3 - x - 2

def df(x):
    return 3*x**2 - 1

x = float(input("Enter initial guess: "))
itr = int(input("Enter number of iterations: "))

for i in range(itr):
    x = x - f(x) / df(x)

print("Root =", round(x, 6))