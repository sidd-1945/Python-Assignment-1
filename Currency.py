amount = int(input())
denom = int(input())

denominations = [100, 50, 20, 10, 5, 2, 1]

start = denominations.index(denom)

for d in denominations[start:]:
    notes = amount // d
    print(f"{d} rupees note: {notes}")
    amount %= d

        