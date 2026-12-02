import matplotlib.pyplot as plt
import numpy as np

xpoint=np.array([1,3,8])
ypoint=np.array([2,5,7])

plt.plot(xpoint,ypoint , '*:r', ms = 10, mec = 'r', mfc = 'g')
plt.show()