from sklearn import datasets
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression


X, y = make_classification(1000, n_features=5,
                           random_state=5)

lr = LogisticRegression(class_weight='auto')


#'penalty': ['l1', 'l2'],
#    'C': [1, 2, 3, 4, 5]
# gridSearchCV
