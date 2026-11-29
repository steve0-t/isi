print ("--------------------------------------------------")
print ("Inteligentne systemy v informatike")
print ("--------------------------------------------------")
print ("")

import numpy as np

a = np.arange(15).reshape(3, 5)

# vyskusat v konzole

print(a.shape)   # tvar

print(a.size)    # velkost

print(a)   # vypis

print(a.sum(1))

print(a.sum(0))