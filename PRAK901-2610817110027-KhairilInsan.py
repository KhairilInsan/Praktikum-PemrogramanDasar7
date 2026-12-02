list = input().split(", ")
add = input()
buy = input()

list.append(add)

if buy in list:
    list.remove(buy)
else:
    print(buy, "tidak ada di daftar")

print("Daftar belanja :", list)
print("Jumlah barang :", len(list))
