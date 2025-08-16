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
folder_tujuan = r"C:\Users\ASUS\Desktop\Hacker\Python Subject"
namafile = str(input('Masukan nama file'))
nama_file = f'{namafile}.txt
isi_file = "Ini adalah file yang dibuat oleh Python."

simpan_file(folder_tujuan, nama_file, isi_file)
