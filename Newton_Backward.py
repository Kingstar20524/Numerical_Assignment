def factorial(n):
    f = 1
    for i in range(1, n+1):
        f *= i
    return f


n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter x values:")
values = input().split()
for v in values:
    x.append(float(v))

print("Enter y values:")
values = input().split()
for v in values:
    y.append(float(v))

h = x[1] - x[0]

diff = []
diff.append(y)

for i in range(1, n):
    temp = []
    for j in range(n - i):
        temp.append(diff[i-1][j+1] - diff[i-1][j])
    diff.append(temp)

xp = float(input("Enter value to interpolate: "))

u = (xp - x[n-1]) / h

result = y[n-1]
u_term = 1

for i in range(1, n):
    u_term = u_term * (u + (i-1))
    result = result + (u_term * diff[i][n-i-1]) / factorial(i)

print("Interpolated value =", round(result, 6))