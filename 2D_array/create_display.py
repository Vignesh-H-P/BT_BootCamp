r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))
a = []

for i in range(r):
    row = list(map(int, input("Enter row elements: ").split()))
    a.append(row)

for row in a:
    print(row)
