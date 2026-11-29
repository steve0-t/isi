import numpy as np
from sklearn.datasets import make_regression
from sklearn.model_selection import KFold


N = 1000
holdout = 200

# priprav syntetickych dat
X, y = make_regression(1001, shuffle=True, random_state=None)
kfold = KFold(n_splits=5)
output_string = "Fold: {}, N_train: {}, N_test: {}"
i=0
for train, test in kfold.split(X):
    print( output_string.format(i, len(y[train]), len(y[test])))
    i=i+1
