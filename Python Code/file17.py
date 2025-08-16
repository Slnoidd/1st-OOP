data1 = [1, 2]
data2 = [3, 4]
data2d = [data1, data2]

from copy import deepcopy
data2dcopy = deepcopy(data2d)

print(f"data2d : {data2d}")
print(f"data2dcopy : {data2dcopy}")
data = data2d[0][1]

print(f"data {data}")

print(f"address asli = {hex(id(data2d[0]))}")
print(f"address copy = {hex(id(data2dcopy[0]))}")
