sayi1 = float(input("1. sayıyı girin: "))
sayi2 = float(input("2. sayıyı girin: "))
sayi3 = float(input("3. sayıyı girin: "))
en_buyuk = sayi1
if sayi2 > en_buyuk:
  en_buyuk = sayi2
if sayi3 > en_buyuk:
  en_buyuk = sayi3
en_kucuk = sayi1
if sayi2 < en_kucuk:
  en_kucuk = sayi2
if sayi3 < en_kucuk:
  en_kucuk = sayi3
print("En büyük sayı:", en_buyuk)
print("En küçük sayı:", en_kucuk)
