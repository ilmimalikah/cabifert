import io
import base64
import time
import os
from PIL import Image, ImageTk
import tkinter as tk
from pengaturan import LEBAR, TINGGI, JEDA_BINGKAI_MS
from simulasi import Simulasi


class Aplikasi:
    def __init__(self, jendela):
        self.jendela = jendela
        self.sim = Simulasi()

        #kanvas kosong tempat gambar Pycairo ditampilkan
        self.kanvas = tk.Canvas(jendela, width=LEBAR, height=TINGGI, highlightthickness=0)
        self.kanvas.pack()

        #menyembunyikan halaman simulasi sementara
        self.kanvas.pack_forget()

        #halaman awal CABIFERT
        self.halaman_awal = tk.Frame(
            self.jendela,
            width=LEBAR,
            height=TINGGI,
            bg="#B9E3FA"
        )
        self.halaman_awal.pack()
        self.halaman_awal.pack_propagate(False)

        #judul aplikasi
        tk.Label(
            self.halaman_awal,
            text="CABIFERT",
            font=("Arial", 32, "bold"),
            bg="#B9E3FA",
            fg="#245B35"
        ).place(relx=0.5, rely=0.30, anchor="center")

        tk.Label(
            self.halaman_awal,
            text="Visualisasi Pemupukan Tanaman Cabai Merah",
            font=("Arial", 14),
            bg="#B9E3FA",
            fg="#333333"
        ).place(relx=0.5, rely=0.40, anchor="center")

        #tombol Play
        self.tombol_play = tk.Button(
            self.halaman_awal,
            text="PLAY",
            font=("Arial", 14, "bold"),
            bg="#287D3C",
            fg="white",
            command=self.mulai_aplikasi
        )
        self.tombol_play.place(
            relx=0.5, rely=0.58,
            anchor="center",
            width=215, height=60
        )

        #tombol Help
        self.tombol_help = tk.Button(
            self.halaman_awal,
            text="HELP",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#245B35",
            command=self.buka_bantuan
        )
        self.tombol_help.place(
            relx=0.5, rely=0.72,
            anchor="center",
            width=215, height=60
        )

        #gambar utama Pycairo
        self.item_gambar = self.kanvas.create_image(
            0, 0, anchor="nw"
        )

        #kotak untuk menampilkan foto fase tanaman
        self.item_kotak_foto = self.kanvas.create_rectangle(
            755, 35, 870, 150,
            fill="white",
            outline="#9E9E9E",
            width=2
        )

        self.item_foto_fase = self.kanvas.create_image(
            812, 92,
            anchor="center"
        )

        self.foto_fase = None
        self.id_fase_foto = None

        #klik mouse dan ketikan keyboard diteruskan ke simulasi
        self.kanvas.bind("<Button-1>", self.saat_klik)
        jendela.bind("<Key>", self.saat_tombol)

        self.waktu_terakhir = time.time()
        self.perbarui()

    def saat_klik(self, event):
        self.sim.klik(event.x, event.y)

    def saat_tombol(self, event):
        self.sim.tombol(event.keysym, event.char)

    def mulai_aplikasi(self):
        self.halaman_awal.pack_forget()
        self.kanvas.pack()
        self.sim.kotor = True

    def buka_bantuan(self):
        #membuat pop-up di atas halaman awal
        self.pop_up_bantuan = tk.Frame(
            self.halaman_awal,
            bg="white",
            highlightbackground="#888888",
            highlightthickness=2
        )

        self.pop_up_bantuan.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=430,
            height=330
        )

        #judul bantuan
        tk.Label(
            self.pop_up_bantuan,
            text="PANDUAN CABIFERT",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#245B35"
        ).pack(pady=(25, 20))

        #isi panduan
        tk.Label(
            self.pop_up_bantuan,
            text=(
                "1. Klik PLAY untuk membuka simulasi.\n\n"
                "2. Masukkan umur tanaman dalam HST.\n\n"
                "3. Masukkan dosis pupuk NPK dalam gram.\n\n"
                "4. Klik Mulai Simulasi untuk melihat hasil.\n\n"
                "5. Amati pertumbuhan tanaman dan hasil pemupukan."
            ),
            font=("Arial", 11),
            bg="white",
            justify="left",
            anchor="w"
        ).pack(padx=20, anchor="w")

        #tombol tutup
        tk.Button(
            self.pop_up_bantuan,
            text="X",
            font=("Arial", 11, "bold"),
            bg="#EEEEEE",
            fg="#333333",
            command=self.pop_up_bantuan.destroy
        ).place(
            relx=0.94,
            rely=0.08,
            anchor="center",
            width=30,
            height=25
        )

    def perbarui_foto(self):
        fase = self.sim.fase

        #belum ada fase yang dipilih
        if fase is None:
            self.kanvas.itemconfig(self.item_foto_fase, image="")
            self.id_fase_foto = None
            return

        #foto tidak perlu dimuat ulang jika fasenya sama
        if self.id_fase_foto == fase["id"]:
            return

        jalur_foto = fase.get("foto", "")

        if not os.path.exists(jalur_foto):
            print("Foto tidak ditemukan:", jalur_foto)
            self.kanvas.itemconfig(self.item_foto_fase, image="")
            self.id_fase_foto = fase["id"]
            return

        gambar = Image.open(jalur_foto)
        gambar.thumbnail((105, 105), Image.Resampling.LANCZOS)

        self.foto_fase = ImageTk.PhotoImage(gambar)

        self.kanvas.itemconfig(
            self.item_foto_fase,
            image=self.foto_fase
        )

        self.id_fase_foto = fase["id"]

    #dipanggil berulang tiap beberapa milidetik
    def perbarui(self):
        sekarang = time.time()
        selisih = sekarang - self.waktu_terakhir
        self.waktu_terakhir = sekarang
        if selisih > 0.1:
            selisih = 0.1
        self.sim.maju(selisih)
        self.perbarui_foto()

        #gambar ulang hanya kalau ada yang berubah
        if self.sim.kotor:
            surface = self.sim.gambar()
            buffer = io.BytesIO()
            surface.write_to_png(buffer)
            data = base64.b64encode(buffer.getvalue()).decode("ascii")
            self.foto = tk.PhotoImage(data=data)
            self.kanvas.itemconfig(self.item_gambar, image=self.foto)
            #pastikan kotak dan foto berada di atas gambar utama
            self.kanvas.tag_raise(self.item_kotak_foto)
            self.kanvas.tag_raise(self.item_foto_fase)

        self.jendela.after(JEDA_BINGKAI_MS, self.perbarui)


jendela = tk.Tk()
jendela.title("CABIFERT - Visualisasi Pemupukan Cabai Merah")
jendela.resizable(False, False)
aplikasi = Aplikasi(jendela)
jendela.mainloop()