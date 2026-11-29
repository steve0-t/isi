import numpy as np
from sklearn import preprocessing
from sklearn import datasets

# loading iris data
iris = datasets.load_iris()
iris_X = iris.data

# creating nan elements in iris data
masking_array = np.random.binomial(1, .25, 
                    iris_X.shape).astype(bool)
iris_X[masking_array] = np.nan

#iris_X[:5]