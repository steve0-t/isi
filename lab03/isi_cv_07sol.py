# random forests

import numpy as np
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Create the dataset with 1,000 samples.
X, y = datasets.make_classification(1000, random_state=500)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=7)

rf = RandomForestClassifier()
rf.fit(X_train, y_train)

y_predict = rf.predict(X_test)


print ("Accuracy:\t", accuracy_score(y_test, y_predict))
print ("Total Correct:\t", (y_test == rf.predict(X_test)).sum())
