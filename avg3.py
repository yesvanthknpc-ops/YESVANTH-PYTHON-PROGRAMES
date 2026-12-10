n = list(map(int, input("enter numbers: ").split(",")))
t = int(input("enter target: "))

for i in range(len(n)):
    if n[i] == t:
        print(i)
