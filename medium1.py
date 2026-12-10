n = int(input("total members: "))
total = 0

for i in range(n):
    salary = float(input("enter salary: "))
    total += salary

print("total:", total)
print("avg:", total / n)
