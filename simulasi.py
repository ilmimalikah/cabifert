import cairo
import textwrap
from pengaturan import LEBAR, TINGGI, TANAMAN_X, TANAMAN_Y
from pengaturan import KOTAK_HST, KOTAK_GRAM, TOMBOL_MULAI
from pengaturan import HST_MAKS, GRAM_MAKS, TOLERANSI, JEDA_EFEK, JEDA_TEKS
from pengaturan import PANEL, PUTIH, GARIS, HITAM, ABU_TEKS, WARNA_ERROR
from pengaturan import WARNA_SESUAI, WARNA_KURANG, WARNA_BERLEBIH, WARNA_TIDAK_ADA
from pengaturan import hex_ke_rgb
from dataset import baca_dataset, cari_fase
from latar import gambar_langit
from latar import gambar_matahari
from latar import gambar_semua_awan
from latar import gambar_tanah
from latar import gambar_gundukan
from latar import gambar_dekorasi_tanah
from tanaman import gambar_tanaman
from pupuk import buat_butiran
from pupuk import waktu_selesai
from pupuk import gambar_butiran
from kotak_input import gambar_kotak_input
from tombol import gambar_tombol
from teks import gambar_teks


#mengecek apakah titik (x, y) berada di dalam sebuah kotak (x, y, lebar, tinggi)
def di_dalam(x, y, kotak):
    kx, ky, lebar, tinggi = kotak
    return kx <= x <= kx + lebar and ky <= y <= ky + tinggi


#membandingkan dosis yang diberikan dengan rekomendasi dari dataset
def tentukan_status(gram, dosis):
    if dosis is None:
        return "tidak_ada"

    batas_bawah = dosis * (1 - TOLERANSI)
    batas_atas = dosis * (1 + TOLERANSI)

    if gram < batas_bawah:
        return "kurang"
    elif gram > batas_atas:
        return "berlebih"
    else:
        return "sesuai"


class Simulasi:
    def __init__(self):
        self.daftar_fase = baca_dataset()

        #isi kotak input
        self.teks_hst = ""
        self.teks_gram = ""
        self.aktif = "hst" #kotak yang sedang dipilih: "hst", "gram", atau ""
        self.pesan_error = ""

        #data simulasi yang sedang berjalan
        self.fase = None #fase hasil pencarian di dataset
        self.hst = 0
        self.gram = 0.0
        self.status = ""
        self.butiran = []
        self.waktu = 0.0
        self.waktu_mendarat = 0.0
        self.berjalan = False

        self.kotor = True #True = gambar perlu dibuat ulang

    def klik(self, x, y):
        if di_dalam(x, y, KOTAK_HST):
            self.aktif = "hst"
        elif di_dalam(x, y, KOTAK_GRAM):
            self.aktif = "gram"
        elif di_dalam(x, y, TOMBOL_MULAI):
            self.mulai()
        else:
            self.aktif = ""

        self.kotor = True

    def tombol(self, keysym, karakter):
        if keysym == "Return":
            self.mulai()
        elif keysym == "Tab":
            if self.aktif == "hst":
                self.aktif = "gram"
            else:
                self.aktif = "hst"
        elif keysym == "BackSpace":
            if self.aktif == "hst":
                self.teks_hst = self.teks_hst[:-1]
            elif self.aktif == "gram":
                self.teks_gram = self.teks_gram[:-1]
        elif len(karakter) == 1 and karakter in "0123456789.,":
            self.ketik(karakter)

        self.kotor = True

    #menambahkan satu karakter ke kotak yang sedang dipilih
    def ketik(self, karakter):
        if self.aktif == "hst":
            #umur hanya angka bulat, paling banyak 3 digit
            if karakter in ".," or len(self.teks_hst) >= 3:
                return
            self.teks_hst = self.teks_hst + karakter
        elif self.aktif == "gram":
            #dosis boleh punya satu koma atau titik desimal
            if len(self.teks_gram) >= 6:
                return
            if karakter in ".," and ("." in self.teks_gram or "," in self.teks_gram):
                return
            self.teks_gram = self.teks_gram + karakter

    def mulai(self):
        #1. cek isi kotak
        if self.teks_hst == "":
            self.pesan_error = "Isi umur tanaman dulu"
            return
        hst = int(self.teks_hst)
        if hst > HST_MAKS:
            self.pesan_error = "Umur maksimal " + str(HST_MAKS) + " HST"
            return

        try:
            gram = float(self.teks_gram.replace(",", "."))
        except ValueError:
            self.pesan_error = "Isi dosis pupuk dulu"
            return

        if gram > GRAM_MAKS:
            self.pesan_error = "Dosis maksimal " + str(GRAM_MAKS) + " gram"
            return

        #2. cari fase di dataset
        fase = cari_fase(self.daftar_fase, hst)
        if fase is None:
            self.pesan_error = "Umur ini tidak ada di dataset"
            return

        #3. siapkan animasi
        self.pesan_error = ""
        self.hst = hst
        self.gram = gram
        self.fase = fase
        self.status = tentukan_status(gram, fase["dosis"])

        jumlah_butir = int(gram + 0.5)      # 1 gram = 1 butir
        self.butiran = buat_butiran(jumlah_butir, TANAMAN_X, TANAMAN_Y)
        self.waktu_mendarat = waktu_selesai(self.butiran)
        self.waktu = 0.0
        self.berjalan = True
        self.aktif = ""
        self.kotor = True

    #memajukan waktu animasi sebanyak dt detik
    def maju(self, dt):
        if not self.berjalan:
            return
        self.waktu = self.waktu + dt
        self.kotor = True
        waktu_akhir = self.waktu_mendarat + JEDA_EFEK + JEDA_TEKS
        if self.waktu >= waktu_akhir:
            self.waktu = waktu_akhir
            self.berjalan = False

    #menyusun satu gambar utuh
    def gambar(self):
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, LEBAR, TINGGI)
        ctx = cairo.Context(surface)

        gambar_langit(ctx)
        gambar_semua_awan(ctx)
        gambar_matahari(ctx)
        gambar_tanah(ctx)
        gambar_dekorasi_tanah(ctx, TANAMAN_X)
        

        if self.fase is not None:
            #tanaman berubah setelah butiran mendarat + jeda
            kondisi = "normal"
            if self.waktu >= self.waktu_mendarat + JEDA_EFEK:
                if self.status == "kurang" or self.status == "berlebih":
                    kondisi = self.status

            gambar_gundukan(ctx, TANAMAN_X, TANAMAN_Y)
            ctx.save()
            ctx.translate(TANAMAN_X, TANAMAN_Y) #pindah ke pangkal batang
            gambar_tanaman(ctx, self.fase["id"], kondisi)
            ctx.restore()

            gambar_butiran(ctx, self.butiran, self.waktu)

        self.gambar_panel(ctx)
        self.gambar_hasil(ctx)

        self.kotor = False
        return surface

    
    #panel input di kiri atas
    def gambar_panel(self, ctx):
        r, g, b = hex_ke_rgb(PANEL)
        ctx.set_source_rgb(r, g, b)
        ctx.rectangle(10, 10, 240, 335)
        ctx.fill()

        gambar_teks(ctx, 25, 40, "INPUT", 18, True)
        gambar_kotak_input(
            ctx, KOTAK_HST, "Umur tanaman",
            self.teks_hst, self.aktif == "hst", "HST"
        )
        gambar_kotak_input(
            ctx, KOTAK_GRAM, "Dosis pupuk NPK",
            self.teks_gram, self.aktif == "gram", "gram"
        )
        gambar_tombol(ctx, TOMBOL_MULAI, "Mulai Simulasi", self.berjalan)

        if self.pesan_error != "":
            gambar_teks(ctx, 25, 285, self.pesan_error, 13, False, WARNA_ERROR)

        gambar_teks(ctx, 25, 320, "Klik kotak lalu ketik angka", 12, False, ABU_TEKS)

    #kotak teks hasil di kanan atas
    def gambar_hasil(self, ctx):
        #kotak hasil
        ctx.rectangle(270, 15, 615, 185)

        r, g, b = hex_ke_rgb(PUTIH)
        ctx.set_source_rgb(r, g, b)
        ctx.fill_preserve()

        r, g, b = hex_ke_rgb(GARIS)
        ctx.set_source_rgb(r, g, b)
        ctx.set_line_width(1)
        ctx.stroke()

        if self.fase is None:
            # gambar_teks(ctx, 285, 45, "Isi umur tanaman dan dosis pupuk,", 16)
            # gambar_teks(ctx, 285, 70, "lalu tekan Mulai Simulasi.", 16)
            return

        waktu_teks = self.waktu_mendarat + JEDA_EFEK + JEDA_TEKS

        if self.waktu < waktu_teks:
            gambar_teks(ctx, 285, 45, "Memberikan pupuk...", 16, False, ABU_TEKS)
            return

        fase = self.fase
        jumlah_butir = int(self.gram + 0.5)

        gambar_teks(
            ctx, 285, 40,
            "Umur " + str(self.hst) + " HST - Fase: " + fase["nama"],
            16, True
        )

        gambar_teks(
            ctx, 285, 62,
            "Kode BBCH: " + fase["bbch"],
            13, False, ABU_TEKS
        )

        gambar_teks(
            ctx, 285, 84,
            "Dosis diberikan: " + "%g" % self.gram + " gram ("
            + str(jumlah_butir) + " butir)",
            14
        )

        if fase["dosis"] is None:
            gambar_teks(
                ctx, 285, 106,
                "Tidak diwajibkan memberikan pupuk di phase ini",
                14
            )
        else:
            bawah = round(fase["dosis"] * (1 - TOLERANSI), 2)
            atas = round(fase["dosis"] * (1 + TOLERANSI), 2)

            gambar_teks(
                ctx, 285, 106,
                "Rekomendasi: " + "%g" % fase["dosis"]
                + " gram (dianggap sesuai: "
                + "%g" % bawah + " sampai "
                + "%g" % atas + " gram)",
                14
            )

        if self.status == "sesuai":
            gambar_teks(
                ctx, 285, 130,
                "Dosis sesuai rekomendasi",
                16, True, WARNA_SESUAI
            )
        elif self.status == "kurang":
            gambar_teks(
                ctx, 285, 130,
                "Kekurangan pupuk",
                16, True, WARNA_KURANG
            )
        elif self.status == "berlebih":
            gambar_teks(
                ctx, 285, 130,
                "Peringatan: kelebihan pupuk",
                16, True, WARNA_BERLEBIH
            )

        #menampilkan deskripsi fase dari dataset
        gambar_teks(ctx, 285, 155, "Deskripsi fase:", 14, True)

        deskripsi = fase.get("deskripsi", "")
        baris_deskripsi = textwrap.wrap(deskripsi, width=92)

        for i, baris in enumerate(baris_deskripsi):
            gambar_teks(
                ctx, 285, 172 + (i * 20),
                baris, 13
            )
