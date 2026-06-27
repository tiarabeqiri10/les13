import numpy as np

arr_2d = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr_2d )

element = arr_2d[1,4]

dimensions = arr_2d.ndim
print(dimensions)

arr_size = arr_2d.size
print(arr_size)

total_sum = np.sum(arr_2d)
print(total_sum)

average = np.mean(arr_2d)
print(average)

sum_rows = np.sum(arr_2d,axis=1)
print(sum_rows)

sum_colums = np.sum(arr_2d, axis=0)
print(sum_colums)

reshaped_array = arr_2d.reshape((5,2))
print(reshaped_array)

sub_array= arr_2d[:2,:2]
print(sub_array)

sub_array_2 = arr_2d[-3:,-3:]
print(sub_array_2)

ret_tuple = arr_2d.shape
print(ret_tuple)



