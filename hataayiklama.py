try:
    a=5
    b=40
    c=a/b
    x=5
    d=2
    isim="OPTİMUS PRİME"
    karakter=isim[8]
except ZeroDivisionError:
    print("payda sifir olamaz")
except NameError as hata:
    print("degisken tanımlanmamis")
except IndexError:
    print("index hatasi")
except Exception as hata:
    print("Bilinmeyen bir hata olustu:",hata)
else:
    print("else blogu calisti")
    print(c)
    print(karakter)
finally:
    print("islem tamamlandi")