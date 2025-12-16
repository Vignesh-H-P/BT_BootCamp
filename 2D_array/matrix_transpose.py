m = int(input("Enter rows: "))
n = int(input("Enter columns: "))
a = []

for i in range(m):
    a.append(list(map(int,
        input(f"Enter {n} values: ").split()))[:n])

print("Matrix:")
for r in a:
    print(r)

print("Transpose:")
t = []
for j in range(n):
    row = []
    for i in range(m):
        row.append(a[i][j])
    t.append(row)

for r in t:
    print(r)
