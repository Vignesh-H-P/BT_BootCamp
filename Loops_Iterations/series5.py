n = int(input("Enter N: "))
i = 1
while i * i <= n:
    if i % 4 != 0:
        print(i * i, end=" ")
    i += 1
