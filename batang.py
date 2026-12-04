import cairo
from pengaturan import BATANG
from pengaturan import hex_ke_rgb


def gambar_batang(ctx, tinggi, tebal=8, warna=BATANG):
    r, g, b = hex_ke_rgb(warna)
    ctx.set_source_rgb(r, g, b)
    ctx.set_line_width(tebal)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0)
    ctx.line_to(0, -tinggi)
    ctx.stroke()