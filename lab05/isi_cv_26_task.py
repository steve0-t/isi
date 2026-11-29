# Use 5-fold crossvalidation with arbitrary classifier

import numpy as np
from sklearn import datasets


X, y = datasets.make_regression(10000, 10, random_state=5)

# uloha: pouzite crosvalidaciu na trenovanie a validaciu modelu -> ++
