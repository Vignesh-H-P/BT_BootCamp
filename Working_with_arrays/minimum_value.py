n = int(input("Enter size of array: "))
arr = []

for i in range(n):
    arr.append(int(input()))

min_value = arr[0]
for i in range(1, n):
    if arr[i] < min_value:
        min_value = arr[i]

print("Minimum value:", min_value)
