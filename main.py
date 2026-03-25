from utils.son_tekshir import musbatmi
from utils.juft_toq import juftmi
from utils.hisoblash import hisobla
from utils.orta_qiymat import orta
from utils.eng_katta import top
from utils.matn_uzunlik import uzunlik
from utils.teskari_matn import teskari
from utils.parol_tekshir import kuchlimi
from utils.musbat_sonlar import filtr

while True:
    print("\n...... MENYU ......")
    print("1 — son musbat yoki manfiyligini tekshirish")
    print("2 — juft yoki toq sonni aniqlash")
    print("3 — ikki son ustida amal bajarish")
    print("4 — o‘rtacha qiymat")
    print("5 — eng katta son")
    print("6 — matn uzunligi")
    print("7 — matnni teskari qilish")
    print("8 — parol kuchliligini tekshirish")
    print("9 — musbat sonlarni ajratish")
    print("0 — chiqish")

    change = input("Tanlangan raqamni kiriting: ")

    if change == "1" and __name__  == "__main__":
        son = int(input("Son kiriting: "))
        print(musbatmi(son))

    elif change == "2" and __name__  == "__main__":
        son = int(input("Son kiriting: "))
        print(juftmi(son))

    elif change == "3" and __name__  == "__main__":
        a = float(input("1-son: "))
        b = float(input("2-son: "))
        amal = input("Amal (+ - * /): ")
        print(hisobla(a, b, amal))

    elif change == "4" and __name__  == "__main__":
        sonlar = int(input("Sonlarni kiriting: ").split())
        print(orta(sonlar))

    elif change == "5" and __name__  == "__main__":
        sonlar = int(input("Sonlarni kiriting: ").split())
        print(top(sonlar))

    elif change == "6" and __name__  == "__main__":
        matn = input("Matn kiriting: ")
        print(uzunlik(matn))

    elif change == "7" and __name__  == "__main__":
        matn = input("Matn kiriting: ")
        print(teskari(matn))

    elif change == "8":
        parol = input("Parol kiriting: ")
        print(kuchlimi(parol))

    elif change == "9" and __name__  == "__main__":
        sonlar = list(map(int, input("Sonlarni probel bilan kiriting: ").split()))
        print(filtr(sonlar))

    elif change == "0" and __name__  == "__main__":
        print("Dastur tugadi")
        break

    else:
        print("xato amal!")
