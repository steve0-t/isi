# Use 5-fold crossvalidation with arbitrary classifier

import numpy as np
from sklearn import datasets
from sklearn import ensemble
from sklearn import model_selection


X, y = datasets.make_regression(10000, 10,  random_state=5)

rf = ensemble.RandomForestRegressor(max_features='log2')
scores = model_selection.cross_val_score(rf, X, y, cv=5) #verbose=3

print(scores)
print("Mean score: " + str(np.mean(scores)))



