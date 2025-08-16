ayam_goreng = 8000
ayam_bakar = 10000
nasi_goreng = 12000
es_teh = 3000
es_jeruk = 4000
print("""
    ==================================
      Menu Makanan dan Minuman
        1. Ayam Goreng     : Rp. 8000
        2. Ayam Bakar      : Rp. 10000
        3. Nasi Goreng     : Rp. 12000
        4. Es Teh          : Rp. 3000
        5. Es Jeruk        : Rp. 4000
    ==================================
      
        """)
jumlah_ayam_goreng = int(input("Jumlah Ayam Goreng: "))
jumlah_ayam_bakar = int(input("Jumlah Ayam Bakar: "))
jumlah_nasi_goreng = int(input("Jumlah Nasi Goreng: "))
jumlah_es_teh = int(input("Jumlah Es Teh: "))
jumlah_es_jeruk = int(input("Jumlah Es Jeruk: "))

data = [["Ayam Goreng", jumlah_ayam_goreng], ["Ayam Bakar", jumlah_ayam_bakar], ["Nasi Goreng", jumlah_nasi_goreng], ["Es Teh", jumlah_es_teh], ["Es Jeruk", jumlah_es_jeruk]]

jum_data = jumlah_ayam_goreng + jumlah_ayam_bakar + jumlah_nasi_goreng + jumlah_es_teh + jumlah_es_jeruk
jumlah_menu = [jumlah_ayam_goreng, jumlah_ayam_bakar, jumlah_nasi_goreng, jumlah_es_teh, jumlah_es_jeruk]
a = -1
b = 0
print("==================================")
while True:
    a += 1
    if int(jumlah_menu[a]) > 0:
        print(f"Pesanan = {data[a][0]} berjumlah {data[a][1]} buah")
        b += (data[a][1])
    if jum_data == b:
        break
print(" ")
print(f"Total Pesanan = {jum_data} buah")
print(f"Total Harga = Rp. {jumlah_ayam_goreng * ayam_goreng + jumlah_ayam_bakar * ayam_bakar + jumlah_nasi_goreng * nasi_goreng + jumlah_es_teh * es_teh + jumlah_es_jeruk * es_jeruk}")
print("==================================")

