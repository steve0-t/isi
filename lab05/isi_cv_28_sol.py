from sklearn import datasets
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV

X, y = make_classification(1000, n_features=5,
                           random_state=5)

lr = LogisticRegression()

params = {
    "C": [0.001, 0.01, 0.1, 1, 10, 100],
    "solver": ["lbfgs", "newton-cg", "liblinear", "sag", "saga"],
    "max_iter": [100, 500, 1000],
    "tol": [1e-3, 1e-4],
    "fit_intercept": [True, False],
    "class_weight": [None, "balanced"]
}


clf = GridSearchCV(estimator = lr, param_grid = params,
                   scoring = 'accuracy', cv = 5, verbose=True, n_jobs=-1)
clf_fit = clf.fit(X,y)

print("Best estimator: ", clf_fit.best_estimator_)
print("Best params: ", clf_fit.best_params_)
print("Mean score of estimator: ", clf_fit.best_score_)



