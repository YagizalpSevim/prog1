adet = 0
durum = int(input("İstenilen toplama sonucunu giriniz (2-12): "))
print(f"\n{'Zar1':<6}{'Zar2':>8}{'Toplam':>8}")
print("-" * 22)
if durum >= 2 and durum <= 12:
    for zar1 in range(1,7):
        for zar2 in range(1,7):
            if zar1 + zar2 == durum:
                print(f" {zar1:<5}{'+':<3}{zar2:>3}{'=':>4}{zar1 + zar2:>3}")
                adet += 1
else:
    print("Lütfen uygun bir sonuç giriniz! (2-12): ")


print(f"\nToplam {adet} tane durum vardır.\n")