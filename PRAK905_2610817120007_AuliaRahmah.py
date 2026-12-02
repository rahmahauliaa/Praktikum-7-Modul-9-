n = int(input())
stock = {}

for i in range(n):
    name, quantity = input().split()
    stock[name] = int(quantity)

m = int(input())

for i in range(m):
    name, sold = input().split()
    sold = int(sold)

    if name not in stock:
        print(f"Barang {name} tidak ada")
    elif stock[name] < sold:
        print(f"Stok {name} tidak cukup")
    else:
        stock[name] -= sold
        print(f"Terjual {name} {sold}, sisa {stock[name]}")

print(f"Stok akhir : {stock}")