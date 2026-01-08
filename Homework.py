import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

print("Q1:")
print(arr[2, 0])

print("Q2:")
print(arr[:, 1])

print("Q3:")
print(arr.dtype)

print("Q4:")
arr_copy = arr.copy()
arr_copy[0, 0] = 999
print(arr)
print(arr_copy)

print("Q5:")
arr_view = arr.view()
arr_view[0, 0] = 1000
print(arr)
print(arr_view)

print("Q6:")
print(arr.shape)

print("Q7:")
rows = arr.shape[0]
cols = arr.shape[1]
for i in range(rows):
    for j in range(cols):
        print(i, j, arr[i, j])

print("Q8:")
arr2 = np.array([[1, 1, 1], [2, 2, 2], [3, 3, 3]])
print(np.vstack((arr, arr2)))
print(np.hstack((arr, arr2)))

print("Q9:")
print(np.hsplit(arr, 3))

print("Q10:")
print(np.where(arr == 60))

print("Q11:")
print(np.sort(arr, axis=1))

print("Q12:")
print(arr[arr > 50])

print("Q13:")
random_arr = np.random.randint(1, 101, size=(2, 3))
print(random_arr)

print("Q14:")
print(np.sqrt(arr))
