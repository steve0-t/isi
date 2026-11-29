# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 15:42:23 2022

@author: Marek
"""
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
import numpy as np

# load the data
data = pd.read_csv('employees_research.csv')
# create dummy low variance data
spam = np.random.uniform(low=0.9, high=1.1, size=(100,))
# create new column with this spam
data["spam"] = spam.tolist()
print(data.shape)

# remove the features with low variance with VarianceThreshold

selector = VarianceThreshold(threshold=(0.05))

new_selection = selector.fit_transform(data)

print(new_selection.shape)