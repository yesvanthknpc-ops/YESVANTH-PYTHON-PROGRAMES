n = int(input("Enter total elements: "))
nums = list(map(int, input("Enter roll numbers: ").split(",")))
target = int(input("Enter target: "))

for i in range(n):
    if nums[i] == target:
        print(i)
        break
else:
    print("Not Found")
n = int(input("Enter total elements: "))
nums = list(map(int, input("Enter roll numbers: ").split(",")))
target = int(input("Enter target: "))

for i in range(n):
    if nums[i] == target:
        print(i)
        break
else:
    print("Not Found")
