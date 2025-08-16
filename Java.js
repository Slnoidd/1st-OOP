
const hargaBarang = {
  apel: 5000,
  jeruk: 7000,
  mangga: 10000
};

function hitungTotalBelanja(daftarBelanja) {
  let total = 0;

  for (let item of daftarBelanja) {
    const namaBarang = item.nama.toLowerCase();
    const jumlah = item.jumlah;

    if (hargaBarang[namaBarang] !== undefined) {
      total += hargaBarang[namaBarang] * jumlah;
    } else {
      console.log(`Barang "${item.nama}" tidak tersedia di daftar harga.`);
    }
  }

  return total;
}


const belanjaHariIni = [
  { nama: "Apel", jumlah: 2 },
  { nama: "Jeruk", jumlah: 3 },
  { nama: "Mangga", jumlah: 1 }
];


const totalHarga = hitungTotalBelanja(belanjaHariIni);
console.log(`Total harga belanja: Rp${totalHarga}`);
