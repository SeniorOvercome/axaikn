# free signals: https://194-242-56-10.sslip.io/m/gh
import numpy as np

print("New Project")
print("-----------")
print(f"We are using numpy version {np.__version__}")
print()

x = np.array([1, 2, 3])
y = np.array([2, 3, 4])

print(np.isin(x, y))
