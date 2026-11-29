# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 15:57:31 2022

@author: Marek
"""
import numpy as np
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import chi2
from sklearn.preprocessing import MinMaxScaler

# load data
X = np.load('X_data.npy')
y = np.load('y_data.npy')

print(X.shape)

# scale the data 



# use select k-best to find most important features


print(X.shape)

print(selector.scores_)