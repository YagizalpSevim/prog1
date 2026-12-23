kac_gun = int(input("Kaç gün okudunuz: "))

okunan_sayfa = []
for j in range(1, kac_gun + 1):
    sayfa = int(input(f"{j}. gün okunan sayfa: "))
    okunan_sayfa.append(sayfa)

ort = sum(okunan_sayfa) / kac_gun
ort_ustu = []
for i in range(kac_gun):
    if okunan_sayfa[i] > ort:
        ort_ustu.append(i + 1)

print(f"Ortalama: {ort:.1f}")
print("Ortalama üstündeki günler:", ort_ustu)