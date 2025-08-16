data_range = range(0, 21, 4)
print(list(data_range))

#list_comprehension
list_pake_for = [i**2 for i in range(0, 21, 4)]
print(list_pake_for)

#list pke for pake if
#menghilangkan angka 5 dan 10
list_pake_for_pake_if = [i for i in range(0, 21) if i != 5 and i != 10]
print(list_pake_for_pake_if)