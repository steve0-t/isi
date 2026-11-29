import numpy as np
from sklearn import datasets
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

n_features=200
X, y = datasets.make_classification(750, n_features=n_features, n_informative=5, random_state=29)


X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.25, random_state=0)

accuracies = []

for depth in np.arange(1, 200,1):
    dt = DecisionTreeClassifier(max_depth=depth)
    
    dt.fit(X_train, y_train)
    
    preds = dt.predict(X_test)
    
    accuracies.append((preds == y_test).mean())
    

f, ax = plt.subplots(figsize=(7, 5))

ax.plot(range(1, 200,1), accuracies, 'ko')
#ax.plot(range(1, n_features+1)[:12], accuracies[:12], color='k')

ax.set_title("Decision Tree Accuracy")
ax.set_ylabel("% Correct")
ax.set_xlabel("Max Depth")
plt.show()
