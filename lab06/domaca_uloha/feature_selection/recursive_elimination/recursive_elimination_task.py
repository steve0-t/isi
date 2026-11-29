# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 16:16:29 2022

@author: Marek
"""
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 16:14:30 2022

@author: Marek
"""
import numpy as np
from sklearn.svm import SVC
from sklearn.feature_selection import RFECV

# load data
X = np.load('X_data.npy')
y = np.load('y_data.npy')

print(X.shape)


# init the classifier and apply the recursive feature selection (RFECV)


print(X.shape)