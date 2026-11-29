# Design a basic search grid in the parameter space
# +Iterate through the grid

from sklearn import datasets
import numpy as np
import itertools as it
from sklearn.tree import DecisionTreeClassifier


X, y = datasets.make_classification(n_samples=2000, n_features=10, random_state=59)

