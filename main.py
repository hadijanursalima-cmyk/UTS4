from utils import *
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()
    print("=== MENU BANGUN DATAR ===")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Jajar Genjang")
    print("5. Layang-Layang")
    print("6. Belah Ketupat")
    print("7. Trapesium")
    print("8. Lingkaran")
    print("9. Heksagon")
    print("10. Pentagon")
    print("11. Keluar")

    pilih = int(input("Pilih bangun datar: "))

    clear()

    if pilih == 1:
        sisi = float(input("Masukkan sisi: "))
        k, l = persegi(sisi)
        print("Keliling persegi:", k)
        print("Luas persegi:", l)

    elif pilih == 2:
        p = float(input("Masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        k, luas = persegi_panjang(p, l)
        print("Keliling persegi panjang:", k)
        print("Luas persegi panjang:", luas)

    elif pilih == 3:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        print("Luas segitiga:", segitiga(alas, tinggi))

    elif pilih == 4:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        print("Luas jajar genjang:", jajar_genjang(alas, tinggi))

    elif pilih == 5:
        d1 = float(input("Masukkan diagonal 1: "))
        d2 = float(input("Masukkan diagonal 2: "))
        print("Luas layang-layang:", layang_layang(d1, d2))

    elif pilih == 6:
        d1 = float(input("Masukkan diagonal 1: "))
        d2 = float(input("Masukkan diagonal 2: "))
        print("Luas belah ketupat:", belah_ketupat(d1, d2))

    elif pilih == 7:
        a = float(input("Masukkan sisi atas: "))
        b = float(input("Masukkan sisi bawah: "))
        t = float(input("Masukkan tinggi: "))
        print("Luas trapesium:", trapesium(a, b, t))

    elif pilih == 8:
        r = float(input("Masukkan jari-jari: "))
        k, l = lingkaran(r)
        print("Keliling lingkaran:", k)
        print("Luas lingkaran:", l)

    elif pilih == 9:
        sisi = float(input("Masukkan sisi: "))
        print("Keliling heksagon:", heksagon(sisi))

    elif pilih == 10:
        sisi = float(input("Masukkan sisi: "))
        print("Keliling pentagon:", pentagon(sisi))

    elif pilih == 11:
        break

    input()