import numpy as np

arr1d = np.array([1, 2, 3, 4, 5])
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
zeros_arr = np.zeros((2, 3))
ones_arr = np.ones((2, 2))
arange_arr = np.arange(0, 10, 2)
linspace_arr = np.linspace(0, 1, 5)

print("1D Array:", arr1d)
print("2D Array:\n", arr2d)
print("Zeros:\n", zeros_arr)
print("Ones:\n", ones_arr)
print("Arange:", arange_arr)
print("Linspace:", linspace_arr)

print("Shape:", arr2d.shape)
print("Dimensions:", arr2d.ndim)
print("Data Type:", arr2d.dtype)
print("Size:", arr2d.size)

print("First element:", arr1d[0])
print("Element at (1, 2):", arr2d[1, 2])
print("1D Slice (1 to 4):", arr1d[1:4])
print("2D Slice (first 2 rows, first 2 cols):\n", arr2d[:2, :2])

bool_mask = arr1d > 2
print("Elements > 2:", arr1d[bool_mask])

fancy_indices = [0, 2, 4]
print("Fancy indexing:", arr1d[fancy_indices])

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)
print("Divide:", a / b)

print("Square root:", np.sqrt(a))
print("Exponential:", np.exp(b))
print("Sine:", np.sin(b))

matrix = np.array([[1, 2, 3], [4, 5, 6]])
row = np.array([10, 20, 30])
print("Broadcasting:\n", matrix + row)

print("Sum:", np.sum(arr1d))
print("Mean:", np.mean(arr1d))
print("Min:", np.min(arr1d))
print("Max:", np.max(arr1d))
print("Std:", np.std(arr1d))

reshaped = np.arange(1, 7).reshape(2, 3)
print("Reshaped:\n", reshaped)
print("Flatten:", reshaped.flatten())
print("Ravel:", reshaped.ravel())
print("Transpose:\n", reshaped.T)

x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])
print("Concatenate axis 0:\n", np.concatenate((x, y), axis=0))
print("Vstack:\n", np.vstack((x, y)))
print("Hstack:\n", np.hstack((x, y)))
print("Split:", np.split(arr1d, [2, 4]))

m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
print("Dot product (np.dot):\n", np.dot(m1, m2))
print("Matrix multiply (@):\n", m1 @ m2)

np.random.seed(42)
print("Random floats [0, 1):\n", np.random.rand(2, 2))
print("Random normal:\n", np.random.randn(2, 2))
print("Random integers:", np.random.randint(1, 10, size=5))
