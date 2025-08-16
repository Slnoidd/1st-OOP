dict = {
    'key1': 'value1',
    'az' : 'AZKA',
    'niz': 'NIZAR',
    'ab' : 'ABIQ'
}

#apabila key ada maka akan mengeprint value 1 yaitu "az", namun apabila sebaliknya maka akan mengeprint "Tidak Ditemukan"
print(dict['az'])
print(dict.get("az", "Tidak Ditemukan"))

#akan menunjukan exsistensi suatu key (True or False)
key = 'az'
check = key in dict
print(f'Apakah {key} ada di dalam dict? {check}')

#apabila key ada maka akan mengganti value, namun apabila sebaliknya maka akan menambah key beserta value baru
dict.update({'niz': 'NIZMI'})
print(dict.get('niz'))

#menghapus key beserta value
del dict['niz']
print(dict.get("niz", "Tidak Ditemukan"))

for teman1 in dict.keys():
    print(dict.get(teman1))

values = dict.values()
print(values)

items = dict.items()
print(items)

for teman in dict:
    print(dict.get(teman))







