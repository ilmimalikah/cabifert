import math
import random
from pengaturan import PUTIH, GARIS
from pengaturan import hex_ke_rgb

Y_AWAL = 0 #butiran mulai jatuh dari tepi atas gambar


#daftar butiran
#jeda mulai jatuh, dan lama jatuh yang acak
def buat_butiran(jumlah, pusat_x, pusat_y):
    daftar = []
    for i in range(jumlah):
        sudut = random.uniform(0, 2 * math.pi)
        jarak = random.uniform(20, 100)
        butir = {
            "x": pusat_x + jarak * math.cos(sudut),
            "y_akhir": pusat_y + jarak * math.sin(sudut) * 0.25,   # dipipihkan agar terlihat di tanah
            "jeda": random.uniform(0, 1.5),
            "durasi": random.uniform(0.7, 1.1),
        }
        daftar.append(butir)
    return daftar


#waktu butiran terakhir mendarat
def waktu_selesai(daftar):
    terakhir = 0.0
    for butir in daftar:
        selesai = butir["jeda"] + butir["durasi"]
        if selesai > terakhir:
            terakhir = selesai
    return terakhir


#menggambar semua butiran pada waktu tertentu
def gambar_butiran(ctx, daftar, waktu):
    for butir in daftar:
        t = (waktu - butir["jeda"]) / butir["durasi"]
        if t <= 0:
            continue #belum mulai jatuh
        if t > 1:
            t = 1 #sudah mendarat
        y = Y_AWAL + (butir["y_akhir"] - Y_AWAL) * t * t #makin lama makin cepat

        ctx.arc(butir["x"], y, 3.5, 0, 2 * math.pi)
        r, g, b = hex_ke_rgb(PUTIH)
        ctx.set_source_rgb(r, g, b)
        ctx.fill_preserve()
        r, g, b = hex_ke_rgb(GARIS)
        ctx.set_source_rgb(r, g, b)
        ctx.set_line_width(0.8)
        ctx.stroke()