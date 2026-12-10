r = list(map(int, input("Enter readings: ").split(",")))
areas = []

for i in r:
    areas = areas + [i * i]

print("Square areas:", areas)
