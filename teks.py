import cairo
from pengaturan import HITAM
from pengaturan import hex_ke_rgb


def gambar_teks(ctx, x, y, isi, ukuran=14, tebal=False, warna=HITAM):
    if tebal:
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    else:
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(ukuran)
    r, g, b = hex_ke_rgb(warna)
    ctx.set_source_rgb(r, g, b)
    ctx.move_to(x, y)
    ctx.show_text(isi)