def fakto(x):
    fa = 1
    for i in range(1, x + 1):
        fa = fa * i
    return fa


m = int(input("m degeri giriniz: "))
n = int(input("n degerini giriniz: "))

c = fakto(m) / (fakto(n) * fakto(m - n))

print("kombinasyon sonucu:", c)