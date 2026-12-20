cumle = input("Cümleyi giriniz: ")
aranan_karakter = input("Aranan karakteri giriniz: ")
kac_kez = 0

for karakter in cumle:
    if karakter == aranan_karakter:
        kac_kez += 1
print(f"'{aranan_karakter}' karakteri cümlede {kac_kez} kez geçmektedir.")