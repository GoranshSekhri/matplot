import matplotlib.pyplot as plt
import numpy as np

xpoints= np.array([1,2,6,8])
ypoints= np.array([1,4,9,16])

plt.plot(xpoints,ypoints , 'h-.r' , ms=15)
plt.show()