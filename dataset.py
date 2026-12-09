import os
import openpyxl


#mengubah teks angka jadi float. "1,67" -> 1.67, kosong -> None
def ubah_angka(nilai):
    if nilai is None:
        return None
    teks = str(nilai).strip().replace(",", ".")
    if teks == "":
        return None
    try:
        return float(teks)
    except ValueError:
        return None


def teks_bersih(nilai):
    if nilai is None:
        return ""
    return str(nilai).strip()


#membaca batas umur
#none pada batas akhir artinya tidak ada batas atas
def baca_batas_hst(nilai_min, nilai_max):
    if isinstance(nilai_min, str) and nilai_min.strip().startswith(">"):
        awal = int(float(nilai_min.strip()[1:])) + 1
        return awal, None

    awal = 0
    if nilai_min is not None:
        awal = int(float(nilai_min))
    akhir = None
    if nilai_max is not None:
        akhir = int(float(nilai_max))
    return awal, akhir


#membaca seluruh fase dari file Excel menjadi daftar
def baca_dataset(nama_file="dataset.xlsx"):
    folder = os.path.dirname(os.path.abspath(__file__))
    jalur = os.path.join(folder, nama_file)
    buku = openpyxl.load_workbook(jalur, data_only=True)
    lembar = buku.active

    daftar = []
    judul = None
    for baris in lembar.iter_rows(values_only=True):
        #cari dulu baris judul kolom
        if judul is None:
            if "nama_fase" in baris:
                judul = baris
            continue

        data = dict(zip(judul, baris))
        if data.get("id") is None:
            continue

        awal, akhir = baca_batas_hst(data.get("hst_min"), data.get("hst_max"))
        id_fase = int(data["id"])

        ekstensi_foto = {
            1: "jpeg",
            2: "jpeg",
            3: "jpeg",
            4: "png",
            5: "jpeg",
            6: "jpeg",
            7: "jpeg",
        }

        fase = {
            "id": int(data["id"]),
            "nama": teks_bersih(data.get("nama_fase")),
            "bbch": teks_bersih(data.get("kode_bbch")),
            "hst_min": awal,
            "hst_max": akhir,
            "ciri": teks_bersih(data.get("ciri_visual")),
            "deskripsi": teks_bersih(data.get("deskripsi")),
            "dosis": ubah_angka(data.get("dosis_gram")),
            "foto": os.path.join(
                folder,
                teks_bersih(data.get("foto"))
            ),
        }
        daftar.append(fase)

        print("Nama fase:", fase["nama"])
        print("Alamat foto:", fase["foto"])
        print("Foto ditemukan:", os.path.exists(fase["foto"]))
    return daftar


#mencari fase yang cocok dengan umur
def cari_fase(daftar, hst):
    for fase in daftar:
        if hst >= fase["hst_min"]:
            if fase["hst_max"] is None or hst <= fase["hst_max"]:
                return fase
    return None
