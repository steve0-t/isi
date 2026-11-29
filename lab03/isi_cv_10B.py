# random forests

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from sklearn import svm

# importovana databaza 
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]

# ako vyzera jedna vzorka dat
print (data[0])

X_train, X_test, y_train, y_test = train_test_split(data, target, test_size=0.25, random_state=33)

x_min, x_max = X_train[:,0].min() - .5, X_train[:, 0].max() + .5
y_min, y_max = y_train.min() - .5, y_train.max() + .5


clf_svr= svm.SVR(kernel='linear')
clf_svr.fit(X_train, y_train)
print ("Score on train " , clf_svr.score(X_train, y_train))

clf_svr_poly= svm.SVR(kernel='poly')
clf_svr_poly.fit(X_train, y_train)
print ("Score on train " , clf_svr_poly.score(X_train, y_train))

clf_svr_rbf= svm.SVR(kernel='rbf')
clf_svr_rbf.fit(X_train, y_train)
print ("Score on train " , clf_svr_rbf.score(X_train, y_train))


