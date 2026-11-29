# random forests

import numpy as np
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import matplotlib.pyplot as plt

# Create the dataset with 1,000 samples.
#X, y = datasets.make_classification(n_samples=5000, n_features=30, n_informative=15, flip_y=.2, weights=[.3, .7])
#X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.25, random_state=0)

X_train = np.load('X_train.npy')
X_test = np.load('X_test.npy')
y_train = np.load('y_train.npy')
y_test = np.load('y_test.npy')

# Perform classification using classifiers of your choice (with any parameter settings)

# Calculate accuracy of classification

# Get the best possible classification
