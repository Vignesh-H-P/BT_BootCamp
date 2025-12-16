n = int(input("Enter size of array: "))
arr = []

for i in range(n):
    arr.append(int(input()))

max_value = arr[0]
for i in range(1, n):
    if arr[i] > max_value:
        max_value = arr[i]

print("Maximum value:", max_value)
