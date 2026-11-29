# random forests

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from sklearn import svm
from sklearn import metrics

# importovana databaza 
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]

# ako vyzera jedna vzorka dat
print (data[0])

X_train, X_test, y_train, y_test = train_test_split(data, target, test_size=0.25, random_state=33)


clf_svr= svm.SVR(kernel='linear')
clf_svr.fit(X_train, y_train)
print ("Score on train " , clf_svr.score(X_train, y_train))


y_pred=clf_svr.predict(X_test)   


print ("Classification report")
print( "Coefficient of determination:{0:.3f}".format(metrics.r2_score(y_test,y_pred)),"\n")
print( "Mean absolute error:{0:.3f}".format(metrics.mean_absolute_error(y_test,y_pred)),"\n")










