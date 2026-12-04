import io
import base64
import time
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
        self.foto = None
        self.item_gambar = self.kanvas.create_image(0, 0, anchor="nw")

        #klik mouse dan ketikan keyboard diteruskan ke simulasi
        self.kanvas.bind("<Button-1>", self.saat_klik)
        jendela.bind("<Key>", self.saat_tombol)

        self.waktu_terakhir = time.time()
        self.perbarui()

    def saat_klik(self, event):
        self.sim.klik(event.x, event.y)

    def saat_tombol(self, event):
        self.sim.tombol(event.keysym, event.char)

    #dipanggil berulang tiap beberapa milidetik
    def perbarui(self):
        sekarang = time.time()
        selisih = sekarang - self.waktu_terakhir
        self.waktu_terakhir = sekarang
        if selisih > 0.1:
            selisih = 0.1
        self.sim.maju(selisih)

        #gambar ulang hanya kalau ada yang berubah
        if self.sim.kotor:
            surface = self.sim.gambar()
            buffer = io.BytesIO()
            surface.write_to_png(buffer)
            data = base64.b64encode(buffer.getvalue()).decode("ascii")
            self.foto = tk.PhotoImage(data=data)
            self.kanvas.itemconfig(self.item_gambar, image=self.foto)

        self.jendela.after(JEDA_BINGKAI_MS, self.perbarui)


jendela = tk.Tk()
jendela.title("CABIFERT - Visualisasi Pemupukan Cabai Merah")
jendela.resizable(False, False)
aplikasi = Aplikasi(jendela)
jendela.mainloop()