n = int(input())
stock = {}

for i in range(n):
    name, quantity = input().split()
    stock[name] = int(quantity)

search_item = input()

for name, quantity in stock.items():
    print(f"{name} : {quantity}")

if search_item in stock:
    print(f"Stok {search_item} saat ini : {stock[search_item]}")
else:
    print(f"Barang {search_item} tidak ada di gudang")