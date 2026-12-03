print("Menü:\n1. Çay\n2. Türk Kahvesi\n3. Ayran\n4. Meyve suyu\n5. Kola")
secim = int(input("Menü numarası (1-5): "))
match secim:
    case 1:
        print("Çay 15 TL")
    case 2:
        print("Türk kahvesi 40 TL")
    case 3:
        print("Ayran 20 TL")
    case 4:
        print("Meyve suyu 25 TL")
    case 5:
        print("Kola 30 TL")
    case _:
        print("Lütfen geçerli bir seçim yapınız")