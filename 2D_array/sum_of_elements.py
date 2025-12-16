r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))
a = []
total = 0

for i in range(r):
    row = list(map(int, input("Enter row elements: ").split()))
    a.append(row)

for row in a:
    for x in row:
        total += x

print("Sum =", total)