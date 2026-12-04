import random
from pengaturan import TINGGI_MAKS
from pengaturan import HIJAU_MUDA, HIJAU_TUA, DAUN_TUA, KUNING_PUCAT
from pengaturan import BUAH_HIJAU, ORANYE, MERAH, BUAH_TUA
from batang import gambar_batang
from daun import pasang_daun
from bunga import gambar_bunga
from bunga import gambar_kuncup
from buah import gambar_buah


#kalau kurang pupuk, warna daun jadi kuning pucat
def pilih_warna_daun(warna_normal, kondisi):
    if kondisi == "kurang":
        return KUNING_PUCAT
    return warna_normal


#menaruh bunga (atau kuncup) di batang: yang pertama di ujung atas, sisanya di samping batang selang-seling kanan dan kiri
def taruh_bunga(ctx, tinggi, jumlah, ukuran, kuncup=False):
    for i in range(jumlah):
        if i == 0:
            x = 0
            y = -tinggi - 5
        else:
            arah = 1 if i % 2 == 1 else -1
            x = arah * 14
            y = -tinggi * (0.5 + 0.1 * i)
        ctx.save()
        ctx.translate(x, y)
        if kuncup:
            gambar_kuncup(ctx, ukuran)
        else:
            gambar_bunga(ctx, ukuran)
        ctx.restore()


#menaruh buah di batang, selang-seling kanan dan kiri, daftar_warna dipakai berurutan (misal hijau, oranye, merah)
def taruh_buah(ctx, tinggi, jumlah, ukuran, daftar_warna):
    for i in range(jumlah):
        arah = 1 if i % 2 == 0 else -1 #1 = kanan, -1 = kiri
        y = -tinggi * (0.3 + 0.12 * i)
        warna = daftar_warna[i % len(daftar_warna)]
        ctx.save()
        ctx.translate(arah * 10, y)
        ctx.scale(arah, 1) #kalau -1, bentuk jadi dibalik
        gambar_buah(ctx, ukuran, warna)
        ctx.restore()

#fase
def gambar_tanaman(ctx, id_fase, kondisi="normal"):
    random.seed(id_fase) #fase yang sama selalu menghasilkan bentuk yang sama

    #efek dari status dosis
    terbakar = (kondisi == "berlebih") #ujung daun cokelat
    skala_buah = 1.0
    if kondisi == "kurang":
        skala_buah = 0.7 #buah mengecil

    if id_fase == 1:
        #Awal Pertumbuhan: hanya batang tipis dan daun kecil hijau muda
        tinggi = TINGGI_MAKS * 0.15
        gambar_batang(ctx, tinggi, 4)
        pasang_daun(ctx, tinggi, 4, pilih_warna_daun(HIJAU_MUDA, kondisi), terbakar)

    elif id_fase == 2:
        #Vegetatif: batang naik, daun lebih banyak
        tinggi = TINGGI_MAKS * 0.45
        gambar_batang(ctx, tinggi, 6)
        pasang_daun(ctx, tinggi, 9, pilih_warna_daun(HIJAU_TUA, kondisi), terbakar)

    elif id_fase == 3:
        #Menjelang Generatif: kuncup bunga mulai terlihat
        tinggi = TINGGI_MAKS * 0.65
        gambar_batang(ctx, tinggi, 7)
        pasang_daun(ctx, tinggi, 11, pilih_warna_daun(HIJAU_TUA, kondisi), terbakar)
        taruh_bunga(ctx, tinggi, 4, 0.8, True)

    elif id_fase == 4:
        #Generatif: bunga mekar, jumlahnya bertambah
        tinggi = TINGGI_MAKS * 0.8
        gambar_batang(ctx, tinggi, 8)
        pasang_daun(ctx, tinggi, 12, pilih_warna_daun(HIJAU_TUA, kondisi), terbakar)
        taruh_bunga(ctx, tinggi, 4, 0.9)

    elif id_fase == 5:
        #Pembentukan Hasil: buah hijau mulai terbentuk
        tinggi = TINGGI_MAKS * 0.95
        gambar_batang(ctx, tinggi, 8)
        pasang_daun(ctx, tinggi, 12, pilih_warna_daun(HIJAU_TUA, kondisi), terbakar)
        taruh_buah(ctx, tinggi, 3, 0.8 * skala_buah, [BUAH_HIJAU])
        taruh_bunga(ctx, tinggi, 1, 0.7)

    elif id_fase == 6:
        #Panen Raya: buah berubah warna hijau -> oranye -> merah
        tinggi = TINGGI_MAKS
        gambar_batang(ctx, tinggi, 8)
        pasang_daun(ctx, tinggi, 12, pilih_warna_daun(HIJAU_TUA, kondisi), terbakar)
        taruh_buah(ctx, tinggi, 5, 1.0 * skala_buah, [BUAH_HIJAU, ORANYE, MERAH, MERAH, MERAH])

    else:
        #Fase Tua: daun menguning dan sedikit, tidak ada bunga, buah tidak matang sempurna
        tinggi = TINGGI_MAKS
        gambar_batang(ctx, tinggi, 8)
        pasang_daun(ctx, tinggi, 5, pilih_warna_daun(DAUN_TUA, kondisi), terbakar)
        taruh_buah(ctx, tinggi, 3, 0.7 * skala_buah, [BUAH_TUA, ORANYE])

    random.seed() #kembalikan acak ke acak biasa (dipakai butiran pupuk)