import math
import random
from pengaturan import HIJAU_TUA, COKELAT_KERING
from pengaturan import hex_ke_rgb


#satu daun, mengarah ke kanan, pangkalnya di titik (0, 0)
def gambar_daun(ctx, panjang, warna=HIJAU_TUA, terbakar=False):
    ctx.save()
    ctx.translate(panjang / 2, 0)
    ctx.scale(panjang / 2, panjang / 6)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    r, g, b = hex_ke_rgb(warna)
    ctx.set_source_rgb(r, g, b)
    ctx.fill()
    ctx.restore()

    if terbakar:
        #oval kecil cokelat di ujung daun
        ctx.save()
        ctx.translate(panjang * 0.88, 0)
        ctx.scale(panjang * 0.12, panjang / 10)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        r, g, b = hex_ke_rgb(COKELAT_KERING)
        ctx.set_source_rgb(r, g, b)
        ctx.fill()
        ctx.restore()


#pasang daun di sepanjang batang, selang-seling kanan dan kiri
#panjang_min = panjang daun paling kecil (piksel), supaya tetap terlihat
def pasang_daun(ctx, tinggi, jumlah, warna=HIJAU_TUA, terbakar=False, panjang_min=16):
    awal = tinggi * 0.13
    jarak = tinggi * 0.8 / jumlah
    for i in range(jumlah):
        y = -awal - i * jarak
        panjang = random.uniform(tinggi * 0.17, tinggi * 0.3)
        if panjang < panjang_min:
            panjang = panjang_min
        sudut = random.uniform(0.3, 0.7)

        ctx.save()
        ctx.translate(0, y)
        if i % 2 == 0:
            ctx.rotate(-sudut) #daun ke kanan atas
        else:
            ctx.rotate(math.pi + sudut) #daun ke kiri atas
        gambar_daun(ctx, panjang, warna, terbakar)
        ctx.restore()