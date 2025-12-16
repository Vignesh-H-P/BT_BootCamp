n = int(input("Enter size of array: "))
arr = []

for i in range(n):
    arr.append(int(input()))

key = int(input("Enter element to search: "))
found = False

for i in range(n):
    if arr[i] == key:
        found = True
        break

if found:
    print("Element Found")
else:
    print("Element Not Found")
