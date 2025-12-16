n = int(input("Enter N: "))

value = 1
diff = 1

while value <= n:
    print(value, end=" ")
    value += diff
    diff += 1
