def sime(sayi):
    orjSayi = sayi
    tersSayi = 0

    while (sayi > 0):
        print("ilk sayi :", sayi, "ters sayı :", tersSayi)
        tersSayi = tersSayi * 10 + sayi % 10
        sayi = int(sayi / 10)

    if (tersSayi == orjSayi):
        return True
    else:
        return False


a = 123721
print(sime(a))