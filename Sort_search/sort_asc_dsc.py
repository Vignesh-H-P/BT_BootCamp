n = int(input())
arr = list(map(int, input().split()))
order = input()   # asc or desc

if order == "asc":
    arr.sort()
else:
    arr.sort(reverse=True)

print(arr)
