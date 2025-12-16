total_amount = float(input("Enter total amount: "))

if total_amount < 500:
    discount = 0
elif total_amount <= 1000:
    discount = total_amount * 0.10
else:
    discount = total_amount * 0.20

final_amount = total_amount - discount

print("Discount =", discount)
print("Final Amount =", final_amount)
