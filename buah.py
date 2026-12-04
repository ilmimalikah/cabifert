from pengaturan import MERAH, TANGKAI
from pengaturan import hex_ke_rgb


def gambar_buah(ctx, ukuran=1.0, warna=MERAH):
    ctx.save()
    ctx.scale(ukuran, ukuran)

    #tangkai kecil
    r, g, b = hex_ke_rgb(TANGKAI)
    ctx.set_source_rgb(r, g, b)
    ctx.rectangle(-2, -10, 4, 12)
    ctx.fill()

    #badan cabai
    r, g, b = hex_ke_rgb(warna)
    ctx.set_source_rgb(r, g, b)
    ctx.move_to(-8, 0)
    ctx.curve_to(-10, 25, -2, 50, 16, 68)
    ctx.curve_to(8, 45, 8, 20, 8, 0)
    ctx.close_path()
    ctx.fill()
    ctx.restore()