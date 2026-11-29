# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 16:10:23 2022

@author: Marek
"""

import numpy as np
from sklearn.feature_selection import SelectFromModel
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC


# load the data
X = np.load('X_data.npy')
y = np.load('y_data.npy')

print(X.shape)


# init the classifier and select the most important features for the given model

clf = SVC(C=1, kernel='linear')
selector = SelectFromModel(clf)

X = selector.fit_transform(X,y)

print(X.shape)