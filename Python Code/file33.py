# Membuat file baru dan menulis isi ke dalamnya
with open("file_baru.txt", "w") as file:
    file.write("Halo, ini adalah isi dari file baru.\n")
import os
print("File akan disimpan di folder ini:")
print(os.getcwd())
