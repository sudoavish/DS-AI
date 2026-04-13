import numpy as np

# a = np.array([1,2,3,4,5])
a = np.array([[1,2,3],[4,5,6]])
print(a)
print(a+2) #all entities are increae by 2 , a**3
print(len(a))
print(type(a)) #numpy.ndarray -> n dimensional array

# b = np.array([[1,2,3],[4,5,6]], dtype= str)
# print(b)
# print(type(b))

print(a.shape) #shape of the array
print(a.ndim) #number of dimensions
print(a.size) #number of elements in the array













print(a[0]) #first row
print(a[0][2])
print(a[:,0]) #first column

a[0][2] = 99





z = np.zeros((3,3), dtype=int) #creates a 3x3 array filled with zeros of integer type
o = np.ones((2,4), dtype=float) #creates a 2x4 array filled with ones of float type
f = np.full((3,3), 50, dtype=int) #creates a 3x3 array filled with the value 50 of integer type
r = np.random.rand(2,3) #creates a 2x3 array filled
i = np.identity(4) #creates a 4x4 identity matrix

#maths and stats functions on array
# a.min() or np.min(a) , max , a**3 ,a.mean() ,np.mean(a),np.sum(a),a.sum()




# given a positive number n greater than 2 , create a numpy array of size(nxn) with all zeroes such that the ones make a shape of +
n=3
byTwo = (int)(n/2)
print(byTwo)
plus = np.zeros((3,3))
plus[:,byTwo] =1
plus[byTwo, :]=1
print (plus)