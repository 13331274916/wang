import numpy as np

# 使用 array() 创建数组
data = [1, 2, 3, 4, 5]
arr = np.array(data)
print(arr)

# 使用 arange() 创建等差数组
arr = np.arange(0, 10, 2)
print(arr)

# 使用 zeros() 创建全零数组
arr_zeros = np.zeros((3, 4))
print(arr_zeros)

# 使用 ones() 创建全一数组
arr_ones = np.ones((2, 5), dtype=int)
print(arr_ones)

# 使用 linspace() 创建线性等分数组
arr_linspace = np.linspace(0, 1, 5)
print(arr_linspace)