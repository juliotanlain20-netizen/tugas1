def isKabisat(tahun):
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False

tahun = int(input("Masukkan tahun: "))

if isKabisat(tahun):
    print(tahun, "adalah tahun kabisat")
else:
    print(tahun, "bukan tahun kabisat")