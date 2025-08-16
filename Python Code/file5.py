def data(nama, *args, **kwargs):
    print(f'Nama: {nama}')
    print('Data Tambahan: '*args)
    print('Apabila dibutuhkan: '**kwargs)

data('azka', 15, 'Stemba', Asal = 'Semarang')