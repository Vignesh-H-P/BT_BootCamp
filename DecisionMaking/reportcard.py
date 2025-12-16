name = input("Enter student name: ")

s1 = float(input("Enter marks in subject 1: "))
s2 = float(input("Enter marks in subject 2: "))
s3 = float(input("Enter marks in subject 3: "))

total = s1 + s2 + s3
average = total / 3

if average >= 60:
    result = "1st Class"
elif average >= 50:
    result = "2nd Class"
elif average >= 35:
    result = "Pass Class"
else:
    result = "Fail"

print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Class Secured:", result)
