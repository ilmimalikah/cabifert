
from pengaturan import HIJAU_TOMBOL, TOMBOL_SIBUK, PUTIH
from pengaturan import hex_ke_rgb
from teks import gambar_teks


def gambar_tombol(ctx, tombol, isi, sibuk=False):
    x, y, lebar, tinggi = tombol

    ctx.rectangle(x, y, lebar, tinggi)
    if sibuk:
        r, g, b = hex_ke_rgb(TOMBOL_SIBUK)
    else:
        r, g, b = hex_ke_rgb(HIJAU_TOMBOL)
    ctx.set_source_rgb(r, g, b)
    ctx.fill()

    #tulisan kira-kira di tengah tombol
    kira_lebar_teks = len(isi) * 9
    gambar_teks(ctx, x + (lebar - kira_lebar_teks) / 2, y + tinggi * 0.64, isi, 16, True, PUTIH)
