import numpy as np
'''
NumPy is a powerful library in Python for numerical computing. It provides support for large, multi-dimensional arrays and matrices, along with a collection of mathematical functions to operate on these arrays efficiently.
a = np.array([1,2,3]) #1D array
# a = np.array([[1,2,3]]) #2D array
print(type(a))
print(np.shape(a)) #shape of array (rows, columns)

aaa = np.array([1,2,3], dtype= float) #dtype is used to specify the data type of the array elements
aaa = np.array([1,2,3], dtype= str)
print(aaa)
print(len(aaa))


b = np.array([[1,2,3],[4,5,6]]) #2D array with 2 rows and 3 columns
print(b)
print(len(b))
print(len(b[0])) 
# print(len(b[1]))

c = np.array([[1,2,3],[4,5,6],[7,8,9]]) #2D array with 3 rows and 3 columns
print(c)
print(len(c))
print(c.ndim) #dimensions of array
print(c.shape) #shape of array (rows, columns)
print(c.dtype) #data type of array elements

'''
'''

a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
print(a)
print(a.ndim)
print(a.shape)

print(a[0][0]) #accessing first element of first row
print(a[1][5])

print(a[0,:]) #accessing all elements of first row
print(a[:,0]) #accessing all elements of first column

a[1,1] = '99'
print(a)



z = np.zeros((3,3), dtype=int) #creates a 3x3 array filled with zeros of integer type
print(z)

o = np.ones((2,4), dtype=float) #creates a 2x4 array filled with ones of float type
print(o)

f = np.full((3,3), 50, dtype=int) #creates a 3x3 array filled with the value 50 of integer type
print(f)

r = np.random.rand(2,3) #creates a 2x3 array filled with random values between 0 and 1
print(r)

ri = np.random.randint(1,10, (3,3)) #creates a 3x3 array filled with random integers between 1 and 9
print(ri)

i = np.identity(4) #creates a 4x4 identity matrix
print(i)

'''

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a)

# a = a+2
# a = a**2
print(a)

print(a.min())
print(np.min(a))
print(a.max())
print(np.max(a))
print(a.sum())
print(np.sum(a))
print(a.mean())
print(np.mean(a))

print(np.min(a, axis=0)) #min of each column
print(np.min(a, axis=1)) #min of each row