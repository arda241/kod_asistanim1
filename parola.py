sistem_parolasi = "Fatih1453"
dogrlama_kodu = 5532
girilen_parola = input("sistem parolanızı giriniz: ")
if girilen_parola == sistem_parolasi:
    print("1. aşama başarılı: parola doğrulandı")
    girilen_kod = int(input("telefonunuza gelen 4 haneli doğrulama kodunu giriniz:"))
    if girilen_kod == dogrlama_kodu:
        print("2. aşama başarılı:kimlik doğrluandı. giriş yapıldı.")
    else:
        print("doğrulama koduhatalı. 2. aşama kod hatası erişim engellendi.")
else:
    print("erişim engellendi: hatalı sstem parolası")