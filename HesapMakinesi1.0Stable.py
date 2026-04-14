while True:


 print ("Merhaba!")



 print ("Hesap Makinesine hoş geldin!")
 secim = input ("Bir tanesini seç ve oraya yazıp entere bas toplama:1 çıkarma:2 çarpma:3 bölme:4 ")

 if secim  == "1":

  sayi1 = int (input("1. sayını yaz"))

  sayi2  = int (input("2.sayıyı yaz"))

  print (sayi1 + sayi2  )
  input ("İşlem bitti. 2 kere Entere bas ve yeniden başla.")



 elif secim == "2":
  sayi3 = int (input("1. sayıyı yaz"))
  sayi4 = int (input("2. sayını yaz"))
  print (sayi3 - sayi4)
  input ("İşlem bitti. 2 kere Entere bas ve yeniden başla.")

 elif secim == "3":
     sayi5 = int (input("1. Sayıyı yaz"))
     sayi6 = int(input("2. Sayıyı yaz"))
     print (sayi5 * sayi6 )
     input("İşlem bitti. 2 kere Entere bas ve yeniden başla.")


 elif secim == "4":
     bolunen = int(input("Bölünen sayıyı gir: "))
     bolen = int(input("Bölen sayıyı gir: "))
     if bolen == 0:
      print("Sıfıra bölme hatası!")
     else:
      print( bolunen // bolen)

      input("İşlem bitti. 2 kere Entere bas ve yeniden başla.")








