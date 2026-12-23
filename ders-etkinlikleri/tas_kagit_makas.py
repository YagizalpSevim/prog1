import random

secim = ["taş", "kağıt", "makas"]

kullanici_skor = 0
bilgisayar_skor = 0

print("--- Taş, Kağıt, Makas oyununa hoş geldiniz! ---")
print("Çıkmak için 'q' tuşuna basabilirsiniz.\n")

while True:
    kullanici_secim =  (input("Seçiminizi yapın (Taş, Kağıt, Makas): ").lower().strip())

    if kullanici_secim == "q":
        print("Oyun sonlandırıldı.")
        print(f"Final skor -> Siz: {kullanici_skor} , Bilgisayar: {bilgisayar_skor}")
        break

    if kullanici_secim not in secim:
        print("\nGeçersiz seçim. Lütfen geçerli bir seçim yapınız (Taş, Kağıt, Makas)")
        continue

    bilgisayar_secim = random.choice(secim)
    print(f"Bilgisayarın seçimi: {bilgisayar_secim}\n")

    if kullanici_secim == bilgisayar_secim:
        print("Berabere!")

    elif(
        (kullanici_secim == "taş" and bilgisayar_secim == "makas")or
        (kullanici_secim == "kağıt" and bilgisayar_secim == "taş")or
        (kullanici_secim == "makas" and bilgisayar_secim == "kağıt")
    ):
        print("Sonuç: Turu Kazandınız!")
        kullanici_skor += 1

    else: 
        print("Sonuç: Turu bilgisayar kazandı!")
        bilgisayar_skor += 1

    print(f"Durum --> Siz: {kullanici_skor} , Bilgisayar: {bilgisayar_skor}")
    print("-" * 30)