'''
depo_kapasite = int(input("Depo kapasitesini giriniz (L): "))
ilk_su = int(input("İlk dakikada basılan su miktarını giriniz (L): "))
toplam = 0
for dakika in range (1, depo_kapasite + 1):
    toplam += ilk_su
    print(f"{dakika}. dakika {toplam} L")
    ilk_su += 3
    if toplam >= depo_kapasite:
        print(f"Depo {dakika}. dakikada doldU!")
        print(f"Taşan su: {toplam - depo_kapasite} L")
        break
'''

depo_kapasite = int(input("Depo kapasitesini giriniz (L): "))
ilk_su = int(input("İlk dakikada basılan su miktarını giriniz (L): "))
toplam = 0
dakika = 0
while toplam <= depo_kapasite:
    toplam += ilk_su
    dakika += 1
    print(f"{dakika}. dakika {toplam} L")
    ilk_su += 3
    if toplam >= depo_kapasite:
        print(f"Depo {dakika}. dakikada doldU!")
        print(f"Taşan su: {toplam - depo_kapasite} L")
        break