num = int(input("Enter number: "))
words = ["Zero","One","Two","Three","Four","Five","Six","Seven","Eight","Nine"]

if num == 0:
    print("Zero")
else:
    result = ""
    while num > 0:
        result = words[num % 10] + " " + result
        num //= 10
    print(result.strip())
