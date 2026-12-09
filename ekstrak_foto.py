import openpyxl
import os

#membaca dataset Excel
workbook = openpyxl.load_workbook("dataset.xlsx")
sheet = workbook.active

#membuat folder untuk menyimpan foto
folder_foto = "foto_fase"
os.makedirs(folder_foto, exist_ok=True)

#mengambil seluruh gambar dari Excel
gambar_excel = sheet._images

#mengurutkan gambar berdasarkan posisi baris
gambar_excel.sort(key=lambda gambar: gambar.anchor._from.row)

#mengekstrak gambar satu per satu
for gambar in gambar_excel:
    baris_excel = gambar.anchor._from.row + 1

    #baris 3 merupakan fase 1
    id_fase = baris_excel - 2

    ekstensi = gambar.format.lower()
    nama_file = f"fase_{id_fase}.{ekstensi}"

    lokasi_file = os.path.join(folder_foto, nama_file)

    #mengambil data gambar dan menyimpannya
    with open(lokasi_file, "wb") as file:
        file.write(gambar._data())

    print(f"Berhasil menyimpan: {nama_file}")

print("Ekstraksi foto selesai!")
