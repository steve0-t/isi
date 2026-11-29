# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 15:41:12 2022

@author: Marek
"""
import pandas as pd
from sklearn.feature_selection import VarianceThreshold


#load the data
data = pd.read_csv('purchases_research.csv')

print(data.shape)

# use variance threshold to remove zero variance data using fit transfor 



print(new_selection.shape)

