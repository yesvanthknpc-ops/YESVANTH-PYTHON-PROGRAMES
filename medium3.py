n = int(input("Total numbers: "))
even = 0
odd = 0

for i in range(n):
    x = int(input("Enter number: "))
    if x % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even:", even)
print("Odd:", odd)

