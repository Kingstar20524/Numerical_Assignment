def gauss_elimination(matrix):
    n = len(matrix)

    for i in range(n):
        max_row = i
        for k in range(i+1, n):
            if abs(matrix[k][i]) > abs(matrix[max_row][i]):
                max_row = k
        matrix[i], matrix[max_row] = matrix[max_row], matrix[i]

        if matrix[i][i] == 0:
            raise ValueError("No unique solution")

        for k in range(i+1, n):
            factor = matrix[k][i] / matrix[i][i]
            for j in range(i, n+1):
                matrix[k][j] -= factor * matrix[i][j]

    x = [0] * n
    for i in range(n-1, -1, -1):
        s = matrix[i][n]
        for j in range(i+1, n):
            s -= matrix[i][j] * x[j]
        x[i] = s / matrix[i][i]

    return x


n = int(input("Enter number of variables: "))

matrix = []
print("Enter each equation row as: a1 a2 ... an b")

for i in range(n):
    values = input("Row " + str(i+1) + ": ").split()
    row = []
    for v in values:
        row.append(float(v))
    matrix.append(row)

solution = gauss_elimination(matrix)

print("Solution:")
for i in range(n):
    print("x" + str(i+1) + " = " + str(round(solution[i], 4)))