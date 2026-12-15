print("TÜYSÜZOĞLUNA HOŞ GELDİNİZ")
isim=input("İsminiz?")
araba_markasi=input("Araba Markaninizi Söylermisiniz?")
if araba_markasi == "FORD" or araba_markasi == "VOLVO":
    araba_modeli=input("Araba Modelinizi Söylermisiniz?")
else:
    print("Maalesef,  biz bu markanin arabasini yapmiyoruz .")
araba_yili=int(input("Arabanizin Yilini Söylermisiniz?"))
araba_yakiti=input("Arabanizin Yakit Tipini Söylermisiniz?")
if araba_yakiti == "DIZEL":
    print("Arabanizin Yakit Tipi DIZEL")
elif araba_yakiti == "BENZIN" or araba_yakiti == "ELEKTRIK":
    print("Maalesef,biz bu yakit tipini desteklemiyoruz.")
araba_kilometre=float(input("Arabanizin Kilometresini Söylermisiniz?"))
araba_sorunu=input("Arabanizin Sorununu Söylermisiniz?")
musteri_numarasi=int(input("Telefon Numaranizi Söylermisiniz?"))   
print("En Kisa Zamanda Sizi Arayacagiz")
print("Bizi Tercih Ettiginiz Icin Tesekkür Ederiz")    
    