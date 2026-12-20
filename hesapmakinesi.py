print("1- Toplama")
print("2- Çıkarma")
print("3- Çarpma")
print("4- Bölme")
secim = input("istediğinizi seçin: ")
sayi1 = float(input("1. sayıyı girin: "))
sayi2 = float(input("2. sayıyı girin: "))
if secim == "1":
  print("Sonuç:", sayi1 + sayi2)
elif secim == "2":
  print("Sonuç:", sayi1 - sayi2)
elif secim == "3":
  print("Sonuç:", sayi1 * sayi2)
elif secim == "4":
  if sayi2 == 0:
    print("Hata: Bir sayı 0'a bölünemez!")
  else:
    print("Sonuç:", sayi1 / sayi2)
    