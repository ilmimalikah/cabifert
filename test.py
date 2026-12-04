from simulasi import Simulasi

#(hst, dosis gram)
daftar_uji = [(1, 2), (20, 2), (50, 2), (65, 2), (100, 2), (200, 2), (250, 2),
              (100, 1), (100, 5)]

for hst, gram in daftar_uji:
    sim = Simulasi()
    sim.teks_hst = str(hst)
    sim.teks_gram = str(gram)
    sim.mulai()
    sim.maju(100)               # loncat ke akhir animasi
    nama_file = "hasil_hst" + str(hst) + "_gram" + str(gram) + ".png"
    sim.gambar().write_to_png(nama_file)
    print("Tersimpan:", nama_file, "| status:", sim.status)
