n = int(input("Total students: "))
passed = 0

for i in range(n):
    m = int(input("Enter mark: "))
    if m >= 60:
        passed += 1

print("Passed:", passed)
