r = list(map(int, input("Enter readings: ").split(",")))

for i in range(len(r)):
    if r[i] < 0:
        r[i] = 0
        
print("updated readings:", r)
