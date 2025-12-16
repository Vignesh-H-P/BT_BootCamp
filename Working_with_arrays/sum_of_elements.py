n = int(input("Enter size of array: "))
arr = []

for i in range(n):
    arr.append(int(input()))

total = 0
for i in range(n):
    total += arr[i]

print("Sum of elements:", total)
