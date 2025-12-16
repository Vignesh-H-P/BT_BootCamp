def check_tax(name, salary):
    if salary > 300000:
        return f"{name} must pay tax"
    else:
        return f"{name} does not need to pay tax"

name = input("Enter name: ")
salary = float(input("Enter salary: "))
print(check_tax(name, salary))
