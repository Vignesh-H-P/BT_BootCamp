r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))
a = []

for i in range(r):
    row = list(map(int, input("Enter row elements: ").split()))
    a.append(row)

key = int(input("Enter element to search: "))
found = False

for row in a:
    if key in row:
        found = True

print("Found" if found else "Not Found")