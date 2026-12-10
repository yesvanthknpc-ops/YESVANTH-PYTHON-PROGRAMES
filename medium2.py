t = int(input("total temp: "))
temps = []

for i in range(t):
    temps.append(int(input("enter temp: ")))

high = temps[0]
low = temps[0]

for s in temps:
    if s > high:
        high = s
    if s < low:
        low = s

print("Highest:", high)
print("Lowest:", low)
