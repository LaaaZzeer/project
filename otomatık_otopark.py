print("Otoparka Hoş Geldiniz!")
plaka = input("Lütfen aracinizin plakasini giriniz: ")
kayit = input("Araciniz Kayitli değil Kayit Yapmak İster misiniz? (Evet/Hayir):")
if kayit.lower() == "evet":
    input("Lütfen aracınızın plakasını tekrar giriniz: ")
    input("Lütfen aracınızın marka ve modelini giriniz: ")
    input("Lütfen İsim ve Soyisminizi giriniz: ")
    print("Kaydınız başarıyla tamamlanmıştır. Otoparktan giriş yapabilirsiniz.")
elif kayit.lower() == "hayir":
    print("Otoparktan çıkış yapabilirsiniz.")
