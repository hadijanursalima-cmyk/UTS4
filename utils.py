def persegi(sisi):
    keliling = 4 * sisi
    luas = sisi * sisi
    return keliling, luas

def persegi_panjang(panjang, lebar):
    keliling = 2 * (panjang + lebar)
    luas = panjang * lebar
    return keliling, luas

def segitiga(alas, tinggi):
    luas = 0.5 * alas * tinggi
    return luas

def jajar_genjang(alas, tinggi):
    luas = alas * tinggi
    return luas

def layang_layang(d1, d2):
    luas = 0.5 * d1 * d2
    return luas

def belah_ketupat(d1, d2):
    luas = 0.5 * d1 * d2
    return luas

def trapesium(a, b, t):
    luas = 0.5 * (a + b) * t
    return luas

def lingkaran(r):
    keliling = 2 * 3.14 * r
    luas = 3.14 * r * r
    return keliling, luas

def heksagon(sisi):
    keliling = 6 * sisi
    return keliling

def pentagon(sisi):
    keliling = 5 * sisi
    return keliling