import math
from pengaturan import LEBAR, TINGGI, GARIS_TANAH
from pengaturan import LANGIT, TANAH, GUNDUKAN
from pengaturan import hex_ke_rgb

def gambar_langit(ctx):
    r, g, b = hex_ke_rgb(LANGIT)
    ctx.set_source_rgb(r, g, b)
    ctx.rectangle(0, 0, LEBAR, GARIS_TANAH)
    ctx.fill()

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