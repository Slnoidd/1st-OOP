def info(nama, *args, **kwargs):
    print(f"Nama: {nama}")
    print("Argumen tambahan:", args)
    print("Argumen kata kunci:", kwargs)
# Memanggil fungsi
info("Alice", 25, "Jakarta", hobi="membaca", pekerjaan="mahasiswa")

