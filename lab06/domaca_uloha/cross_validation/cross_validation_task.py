# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 13:22:30 2022

@author: Marek
"""

from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
#import sklearn.ensemble.RandomForestClassifier as rf
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_score


#load the data
X = np.load('X_data.npy', allow_pickle=True)
y = np.load('y_data.npy', allow_pickle=True)


# create pipeline with scaler and SVC classifier
pipe_svc = Pipeline([('scl', ),
                     ('clf', )])

# train with traditionally split data - train_test_split, use 20% test (hold-out)



# print results

print('Hold-Out Accuracy:', pipe_svc.score(X_test, y_test))

print ("Cross validation:")
   
# now init the cross validation, split to 5 parts



scores = []
holdout_scores = []


# test each fold using SKF.split in loop

for train, test in skf.split(X_train, y_train):
    # fit and eval on fold
    
    scores.append(score)
    # eval on hold-out for comparison
    
    holdout_scores.append(ho_score)
    print('    Train class samples: %s, Acc: %.3f, hold-out acc: %.3f' % (
          np.shape(y_train)[0], score, ho_score))


print('fold score results: %s' % scores)
print('Accuracy mean: %.3f +/- %.3f' % (np.mean(scores), np.std(scores)))

print("-----------------")


# testing by a single cross_val_score - use 5 as cv



# validation results

print('cross_val_score results: %s' % scores)
print('Accuracy mean: %.3f +/- %.3f' % (np.mean(scores), np.std(scores)))
print("-----------------")


print('cross_val_score results for hold-out: %s' % holdout_scores)
print('Accuracy mean for hold-out: %.3f +/- %.3f' % (np.mean(holdout_scores), np.std(holdout_scores)))
print("-----------------")