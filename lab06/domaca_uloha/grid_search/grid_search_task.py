# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 15:10:31 2022

@author: Marek
"""
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV
import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

# load the data
X = np.load('X_data.npy', allow_pickle=True)
y = np.load('y_data.npy', allow_pickle=True)

# create pipeline with scaler and classifier without any parameters set
pipe_svc = Pipeline([('scl', ),
                     ('clf', )])

# set parameter range to values of power of 10
param_range = 


# define the parameter grid
param_grid = []


# init gridsearch cv
gs = 


# split the data



# fit grid search
gs = 

print('All scores: ', gs.cv_results_['mean_test_score'])
print('Best score: ', gs.best_score_)
print('Best parameters: ', gs.best_params_)
print('Test accuracy: ', gs.score(X_test, y_test))