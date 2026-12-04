LEBAR = 900
TINGGI = 600
GARIS_TANAH = 360

#pangkal batang
TANAMAN_X = 580
TANAMAN_Y = 540

#tinggi batang
TINGGI_MAKS = 330

#letak elemen input(x, y, lebar, tinggi)
KOTAK_HST = (25, 72, 210, 36)
KOTAK_GRAM = (25, 150, 210, 36)
TOMBOL_MULAI = (25, 215, 210, 44)

#aturan simulasi
HST_MAKS = 365
GRAM_MAKS = 100
TOLERANSI = 0.25
JEDA_EFEK = 2.0
JEDA_TEKS = 0.5
JEDA_BINGKAI_MS = 40

LANGIT = "#BFE6FF"
TANAH = "#6F4B26"
GUNDUKAN = "#5A3A1C"
BATANG = "#4E7A33"
HIJAU_MUDA = "#9CCC65" #daun tanaman muda
HIJAU_TUA = "#2E7D32" #daun tanaman normal
DAUN_TUA = "#B5A642" #daun menguning (fase tua)
KUNING_PUCAT = "#C0CA33" #daun saat kekurangan pupuk
COKELAT_KERING = "#6D4C41" #ujung daun saat kelebihan pupuk
BUAH_HIJAU = "#558B2F"
ORANYE = "#F57C00"
MERAH = "#D81B1B"
BUAH_TUA = "#B5651D"
TANGKAI = "#33691E"

PANEL = "#F5F5F5"
GARIS = "#9E9E9E"
BIRU = "#1565C0"
HIJAU_TOMBOL = "#2E7D32"
TOMBOL_SIBUK = "#9E9E9E"
HITAM = "#000000"
ABU_TEKS = "#616161"
PUTIH = "#FFFFFF"
WARNA_ERROR = "#C62828"
WARNA_SESUAI = "#2E7D32"
WARNA_KURANG = "#E65100"
WARNA_BERLEBIH = "#C62828"
WARNA_TIDAK_ADA = "#455A64"

def hex_ke_rgb(kode):
    kode = kode.lstrip("#")
    r = int(kode[0:2], 16) / 255
    g = int(kode[2:4], 16) / 255
    b = int(kode[4:6], 16) / 255
    return (r, g, b)