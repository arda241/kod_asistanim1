rol_bilgisi = input("Rolunuzu girin: ")
rol_bilgisi = rol_bilgisi.lower()
if rol_bilgisi == "yönetici":
    print("erişim izne verildi. Hoşgeldiniz sayın yönetici")
elif rol_bilgisi == "personel":
    guvenlik_derecesi = int(input("güvenlik derecenizi girin "))
    if guvenlik_derecesi >= 3:
        print("erişim iznii verildi laboratuvar alanına geçebilirsiniz")
    else:
        print("erişim engellendi yetersiz güvenlik derecesi")
else:
    print("hatalı rol tanımlanmamış güvenlik protokolü devreye girdi")