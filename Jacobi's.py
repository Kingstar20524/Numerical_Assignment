def jacobi(matrix, x, itr):
    n = len(matrix)

    for k in range(itr):
        new_x = x.copy()
        for i in range(n):
            s = matrix[i][n]
            for j in range(n):
                if j != i:
                    s -= matrix[i][j] * x[j]
            new_x[i] = s / matrix[i][i]
        x = new_x

    return x


n = int(input("Enter number of variables: "))

matrix = []
print("Enter augmented matrix (a1 a2 ... an b):")

for i in range(n):
    values = input("Row " + str(i+1) + ": ").split()
    row = []
    for v in values:
        row.append(float(v))
    matrix.append(row)

x = []
print("Enter initial guess values:")
values = input().split()
for v in values:
    x.append(float(v))

itr = int(input("Enter number of iterations: "))

solution = jacobi(matrix, x, itr)

print("Solution:")
for i in range(n):
    print("x" + str(i+1) + " = " + str(round(solution[i], 4)))