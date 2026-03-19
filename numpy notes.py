import numpy as np

# ---------- x ---------- numpy basics ---------- x ----------

arr = np.array([10,20,30,40,50])  #creating numpy array

# print(arr) #print array
# print(type(arr)) #type of array
# print(arr.shape) #shape of array
# print(arr.ndim) #number of dimensions
# print(arr.size) #total number of elements
# print(arr.dtype) #data type of elements


# ---------- x ---------- creating arrays ---------- x ----------

# arr1 = np.zeros(5) #array with all zeros
# arr2 = np.ones(5) #array with all ones
# arr3 = np.arange(1,10) #range array (start,end)
# arr4 = np.arange(0,20,2) #range with step size
# arr5 = np.linspace(0,1,5) #equal spaced numbers
# arr6 = np.random.rand(5) #random numbers between 0 and 1
# arr7 = np.random.randint(1,100,5) #random integers

# print(arr1)
# print(arr2)
# print(arr3)
# print(arr4)
# print(arr5)
# print(arr6)
# print(arr7)


# ---------- x ---------- multi dimensional arrays ---------- x ----------

matrix = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

# print(matrix)
# print(matrix.shape) #(rows,columns)
# print(matrix.ndim) #dimensions


# ---------- x ---------- indexing and slicing ---------- x ----------

# print(arr[0]) #first element
# print(arr[-1]) #last element
# print(arr[1:4]) #slicing

# print(matrix[0,1]) #row 0 column 1
# print(matrix[1]) #second row
# print(matrix[:,1]) #second column


# ---------- x ---------- array operations ---------- x ----------

a = np.array([10,20,30])
b = np.array([1,2,3])

# print(a + b) #addition
# print(a - b) #subtraction
# print(a * b) #multiplication
# print(a / b) #division

# print(a + 5) #broadcasting
# print(a * 2)


# ---------- x ---------- mathematical functions ---------- x ----------

# print(np.sum(a)) #sum of elements
# print(np.mean(a)) #mean
# print(np.median(a)) #median
# print(np.std(a)) #standard deviation
# print(np.var(a)) #variance
# print(np.min(a)) #minimum
# print(np.max(a)) #maximum


# ---------- x ---------- reshaping arrays ---------- x ----------

arr2 = np.arange(1,10)

# print(arr2.reshape(3,3)) #reshape into matrix
# print(arr2.reshape(1,9))


# ---------- x ---------- flattening arrays ---------- x ----------

matrix2 = np.array([
    [1,2,3],
    [4,5,6]
])

# print(matrix2.flatten()) #convert matrix into 1D array
# print(matrix2.ravel()) #another method to flatten


# ---------- x ---------- stacking arrays ---------- x ----------

a1 = np.array([1,2,3])
a2 = np.array([4,5,6])

# print(np.vstack((a1,a2))) #vertical stacking
# print(np.hstack((a1,a2))) #horizontal stacking


# ---------- x ---------- splitting arrays ---------- x ----------

arr3 = np.array([1,2,3,4,5,6])

# print(np.split(arr3,3)) #split array into parts


# ---------- x ---------- unique and sorting ---------- x ----------

arr4 = np.array([5,3,8,3,1,5])

# print(np.unique(arr4)) #unique elements
# print(np.sort(arr4)) #sorted array


# ---------- x ---------- matrix operations ---------- x ----------

m1 = np.array([
    [1,2],
    [3,4]
])

m2 = np.array([
    [5,6],
    [7,8]
])

# print(np.dot(m1,m2)) #matrix multiplication
# print(m1.T) #transpose of matrix


# ---------- x ---------- random numbers ---------- x ----------

# print(np.random.rand(3,3)) #random matrix
# print(np.random.randint(1,10,(3,3))) #random integers matrix


# ---------- x ---------- statistics ---------- x ----------

arr5 = np.array([10,20,30,40,50])

# print("mean",arr5.mean())
# print("median",arr5.median())
# print("standard deviation",arr5.std())
# print("variance",arr5.var())
# print("minimum",arr5.min())
# print("maximum",arr5.max())
# print("sum",arr5.sum())
# print("shape",arr5.shape)
# print("size",arr5.size)
# print("data type",arr5.dtype)