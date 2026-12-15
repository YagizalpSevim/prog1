sayilar = input("sayıları gir: ").split()
liste = []
for sayi in sayilar:
    liste.append(int(sayi))
print("toplam: ", sum(liste))
print("max: ", max(liste))
