shopping_list = input().split(", ")
new_item = input()
bought_item = input()

shopping_list.append(new_item)

if bought_item in shopping_list:
    shopping_list.remove(bought_item)
else:
    print(f"{bought_item} tidak ada di daftar")

print(f"Daftar belanja : {shopping_list}")
print(f"Jumlah barang : {len(shopping_list)}")