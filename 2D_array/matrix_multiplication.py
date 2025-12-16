r1 = int(input("Rows of matrix 1: "))
c1 = int(input("Columns of matrix 1: "))
A = []

for i in range(r1):
    A.append(list(map(int, input("Enter row values: ").split())))

r2 = int(input("Rows of matrix 2: "))
c2 = int(input("Columns of matrix 2: "))
B = []

for i in range(r2):
    B.append(list(map(int, input("Enter row values: ").split())))

if c1 != r2:
    print("Multiplication not possible")
else:
    C = [[0]*c2 for i in range(r1)]

    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                C[i][j] = C[i][j] + A[i][k] * B[k][j]

    print("Result:")
    for row in C:
        print(row)