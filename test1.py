import numpy as np
x=[1, 2, 3]
y=[4,5,6]

x_array=np.array(x)
y_array=np.array(y)

mean= np.mean(x_array)
print( "mean" + str(mean))
print(y_array)
print(x_array*y_array)