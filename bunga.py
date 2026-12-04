import math


#bunga mekar: 5 kelopak putih n 1 tengah kuning
def gambar_bunga(ctx, ukuran=1.0):
    ctx.save()
    ctx.scale(ukuran, ukuran)

    for k in range(5):
        sudut = k * 2 * math.pi / 5
        ctx.arc(10 * math.cos(sudut), 10 * math.sin(sudut), 7, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill_preserve()
        ctx.set_source_rgb(0.7, 0.7, 0.7)
        ctx.set_line_width(1)
        ctx.stroke()

    ctx.arc(0, 0, 5, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 0.85, 0.1)
    ctx.fill()
    ctx.restore()


#kuncup bunga: bulatan hijau kecil dengan ujung putih
def gambar_kuncup(ctx, ukuran=1.0):
    ctx.save()
    ctx.scale(ukuran, ukuran)

    ctx.arc(0, 0, 5, 0, 2 * math.pi)
    ctx.set_source_rgb(0.55, 0.75, 0.35)
    ctx.fill()

    ctx.arc(0, -3, 2.5, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    ctx.restore()