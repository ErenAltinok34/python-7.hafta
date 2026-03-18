def ebob(sayi1, sayi2):
    kucuk = min(sayi1, sayi2)
    ebob = 1

    for i in range(1, kucuk + 1):
        if (sayi1 % i == 0) and (sayi2 % i == 0):
            ebob = i

    return ebob


sayi1 = int(input("birinci sayiyi giriniz: "))
sayi2 = int(input("ikinci sayiyi giriniz: "))

sonuc = ebob(sayi1, sayi2)
print("Ebob:", sonuc)