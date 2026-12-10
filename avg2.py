votes = ["A", "B", "A", "C", "A", "B"]
count = 0

for v in votes:
    if v == "A":
        count += 1

print("Votes for A:", count)
