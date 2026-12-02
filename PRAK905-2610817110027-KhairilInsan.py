n = int(input())
stock = {}

for i in range(n):
    name, amount = input().split()
    stock[name] = int(amount)

m = int(input())

for i in range(m):
    name, amount = input().split()
    amount = int(amount)

    if name not in stock:
        print("Barang", name, "tidak ada")
    elif stock[name] < amount:
        print("Stok", name, "tidak cukup")
    else:
        stock[name] -= amount
        print(f"Terjual {name} {amount}, sisa {stock[name]}")

print("Stok akhir :", stock)
