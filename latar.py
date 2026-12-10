import math
from pengaturan import LEBAR, TINGGI, GARIS_TANAH
from pengaturan import LANGIT, TANAH, GUNDUKAN
from pengaturan import hex_ke_rgb

def gambar_langit(ctx):
    r, g, b = hex_ke_rgb(LANGIT)
    ctx.set_source_rgb(r, g, b)
    ctx.rectangle(0, 0, LEBAR, GARIS_TANAH)
    ctx.fill()
    
def gambar_awan(ctx, x, y, ukuran=1.0):
    ctx.save()

    ctx.translate(x, y)
    ctx.scale(ukuran, ukuran)

    ctx.set_source_rgb(1, 1, 1)

    # Gumpalan kiri
    ctx.arc(20, 25, 18, 0, 2 * math.pi)

    # Gumpalan tengah
    ctx.arc(43, 12, 23, 0, 2 * math.pi)

    # Gumpalan kanan
    ctx.arc(68, 25, 18, 0, 2 * math.pi)

    # Bagian bawah awan
    ctx.rectangle(20, 25, 48, 18)

    ctx.fill()
    ctx.restore()

def gambar_matahari(ctx):
    ctx.save()

    ctx.set_source_rgb(1.0, 0.85, 0.1)

    for sudut in range(0, 360, 45):
        ctx.save()
        ctx.translate(700, 250)
        ctx.rotate(math.radians(sudut))
        ctx.rectangle(-2, -40, 4, 10)
        ctx.fill()
        ctx.restore()

    ctx.set_source_rgb(1.0, 0.75, 0.0)
    ctx.arc(700, 250, 20, 0, 2 * math.pi)
    ctx.fill()

    ctx.restore()

def gambar_semua_awan(ctx):
    gambar_awan(ctx, 290, 220, 1.0)
    gambar_awan(ctx, 520, 250, 0.8)
    gambar_awan(ctx, 750, 220, 0.9)

def gambar_rumput(ctx, x, y, ukuran=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(ukuran, ukuran)

    # Rumput kiri
    ctx.set_source_rgb(0.20, 0.52, 0.10)
    ctx.move_to(0, 0)
    ctx.curve_to(-15, -15, -28, -38, -22, -55)
    ctx.curve_to(-5, -42, -5, -15, 0, 0)
    ctx.fill()

    # Rumput tengah kiri
    ctx.set_source_rgb(0.32, 0.68, 0.12)
    ctx.move_to(0, 0)
    ctx.curve_to(-10, -25, -12, -48, -5, -62)
    ctx.curve_to(7, -43, 5, -15, 0, 0)
    ctx.fill()

    # Rumput tengah
    ctx.set_source_rgb(0.22, 0.62, 0.10)
    ctx.move_to(0, 0)
    ctx.curve_to(-3, -30, 5, -55, 13, -68)
    ctx.curve_to(20, -42, 9, -12, 0, 0)
    ctx.fill()

    # Rumput kanan
    ctx.set_source_rgb(0.40, 0.75, 0.14)
    ctx.move_to(0, 0)
    ctx.curve_to(12, -20, 25, -42, 34, -43)
    ctx.curve_to(32, -20, 13, -5, 0, 0)
    ctx.fill()

    # Rumput paling kanan
    ctx.set_source_rgb(0.28, 0.60, 0.10)
    ctx.move_to(0, 0)
    ctx.curve_to(8, -12, 15, -30, 22, -34)
    ctx.curve_to(25, -15, 12, -5, 0, 0)
    ctx.fill()

    ctx.restore()

# =================================
# FUNGSI MENGGAMBAR BATU
# =================================

def gambar_batu(ctx, x, y, ukuran=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(ukuran, ukuran)

    # Bentuk utama batu
    ctx.set_source_rgb(0.48, 0.46, 0.43)
    ctx.move_to(-18, 5)
    ctx.curve_to(-17, -5, -9, -14, 0, -13)
    ctx.curve_to(10, -16, 19, -7, 21, 3)
    ctx.curve_to(17, 10, -10, 12, -18, 5)
    ctx.fill()

    # Bagian terang batu
    ctx.set_source_rgb(0.65, 0.63, 0.59)
    ctx.move_to(-10, 0)
    ctx.curve_to(-8, -8, 0, -11, 7, -8)
    ctx.curve_to(2, -3, -3, 0, -10, 0)
    ctx.fill()

    ctx.restore()


# =================================
# FUNGSI MENGGAMBAR DEKORASI TANAH
# =================================

def gambar_dekorasi_tanah(ctx, tanaman_x):
    # Posisi rumput (kiri, tengah, kanan)
    
    posisi_rumput = [
        (0.02 * LEBAR, 1.5),
        (0.08 * LEBAR, 0.9),
        (0.14 * LEBAR, 1.0),
        (0.21 * LEBAR, 0.85),
        (0.28 * LEBAR, 1.1),
        (0.35 * LEBAR, 0.9),
        (0.43 * LEBAR, 1.0),
        (0.57 * LEBAR, 1.0),
        (0.65 * LEBAR, 0.9),
        (0.72 * LEBAR, 1.1),
        (0.79 * LEBAR, 0.85),
        (0.86 * LEBAR, 1.0),
        (0.92 * LEBAR, 0.9),
        (0.98 * LEBAR, 1.5),
    ]

    for x, ukuran in posisi_rumput:
        # Menjaga area pangkal tanaman tetap kosong
        if abs(x - tanaman_x) > 85:
            gambar_rumput(
                ctx, x, GARIS_TANAH + 12, ukuran
            )

    # Posisi batu di permukaan tanah bagian bawah
    
    # Posisi batu di permukaan tanah
    posisi_batu = [
        (0.04 * LEBAR, 110, 0.65),
        (0.10 * LEBAR, 75, 0.75),
        (0.17 * LEBAR, 160, 0.55),
        (0.23 * LEBAR, 120, 0.7),
        (0.30 * LEBAR, 190, 0.65),
        (0.37 * LEBAR, 85, 0.6),
        (0.44 * LEBAR, 150, 0.8),
        (0.52 * LEBAR, 110, 0.65),
        (0.59 * LEBAR, 190, 0.7),
        (0.66 * LEBAR, 125, 0.75),
        (0.73 * LEBAR, 165, 0.6),
        (0.80 * LEBAR, 90, 0.7),
        (0.87 * LEBAR, 180, 0.65),
        (0.93 * LEBAR, 120, 0.8),
        (0.98 * LEBAR, 200, 0.6),
    ]


    for x, jarak_bawah, ukuran in posisi_batu:
        if abs(x - tanaman_x) > 75:
            gambar_batu(
                ctx, x, GARIS_TANAH + jarak_bawah, ukuran
            )
            
def gambar_tanah(ctx):
    r, g, b = hex_ke_rgb(TANAH)
    ctx.set_source_rgb(r, g, b)
    ctx.rectangle(0, GARIS_TANAH, LEBAR, TINGGI - GARIS_TANAH)
    ctx.fill()

def gambar_gundukan(ctx, x, y):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(45, 10)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    r, g, b = hex_ke_rgb(GUNDUKAN)
    ctx.set_source_rgb(r, g, b)
    ctx.fill()
    ctx.restore()