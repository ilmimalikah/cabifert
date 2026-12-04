from pengaturan import PUTIH, GARIS, BIRU, HITAM, ABU_TEKS
from pengaturan import hex_ke_rgb
from teks import gambar_teks


def gambar_kotak_input(ctx, kotak, label, isi, aktif, satuan):
    x, y, lebar, tinggi = kotak

    gambar_teks(ctx, x, y - 8, label, 14, True)

    #kotak isian
    ctx.rectangle(x, y, lebar, tinggi)
    r, g, b = hex_ke_rgb(PUTIH)
    ctx.set_source_rgb(r, g, b)
    ctx.fill_preserve()
    if aktif:
        r, g, b = hex_ke_rgb(BIRU)
        ctx.set_line_width(3)
    else:
        r, g, b = hex_ke_rgb(GARIS)
        ctx.set_line_width(1)
    ctx.set_source_rgb(r, g, b)
    ctx.stroke()

    #isi ketikan
    tampil = isi
    if aktif:
        tampil = isi + "|"
    gambar_teks(ctx, x + 10, y + tinggi * 0.67, tampil, 17, False, HITAM)

    #satuan
    gambar_teks(ctx, x + lebar - 50, y + tinggi * 0.67, satuan, 14, False, ABU_TEKS)
