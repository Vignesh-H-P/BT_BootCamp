n = int(input("Enter N: "))
for i in range(1, n + 1):
    sq = i * i
    if i % 2 == 0:
        print(-sq)
    else:
        print(sq)
