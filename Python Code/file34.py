import os

def simpan_file(path_folder, nama_file, isi):
    # Pastikan folder ada
    os.makedirs(path_folder, exist_ok=True)

    # Gabungkan path folder dan nama file
    path_lengkap = os.path.join(path_folder, nama_file)

    # Tulis isi ke file
    with open(path_lengkap, "w", encoding="utf-8") as f:
        f.write(isi)

    print(f"File '{nama_file}' berhasil disimpan di:\n{path_lengkap}")

# 🔽 Contoh Penggunaan:
foldertujuan = str(input('Masukkan folder tujuan : '))
folder_tujuan = rf'{foldertujuan}'
namafile = str(input('Masukkan nama file : '))
nama_file = f"{namafile}.txt"
isi_file_uji_coba = None
isi_file = []
while isi_file_uji_coba != 'Slnoid Out':
    isi_file_uji_coba = str(input('Masukkan isi file : '))
    isi_file.append(isi_file_uji_coba)
isi_file = str(isi_file)
simpan_file(folder_tujuan, nama_file, isi_file)
