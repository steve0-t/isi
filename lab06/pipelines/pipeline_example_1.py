import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.pipeline import Pipeline
from sklearn.svm import SVR
from sklearn import metrics
import matplotlib.pyplot as plt

# 1. Load Boston housing dataset manually (since it's deprecated in sklearn)
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
X = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
y = raw_df.values[1::2, 2]

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Define pipeline: scaling → feature selection → model
pipe = Pipeline([
    ('scaler', StandardScaler()),
    ('select', SelectKBest(score_func=f_regression)),
    ('svr', SVR())
])

# 4. Define parameter grid
param_grid = {
    'select__k': [5, 8, 10, 12],
    'svr__kernel': ['linear', 'rbf'],
    'svr__C': [0.1, 1, 10, 100],
    'svr__gamma': ['scale', 'auto']
}

# 5. Grid search
grid = GridSearchCV(pipe, param_grid, cv=5, scoring='r2', n_jobs=-1, verbose=2)
grid.fit(X_train, y_train)

# 6. Evaluate
best_model = grid.best_estimator_
y_pred = best_model.predict(X_test)

print("\nBest parameters:", grid.best_params_)
print("Best CV R²:", grid.best_score_)
print("Test R²:", metrics.r2_score(y_test, y_pred))


# 7. Plot predicted vs actual
plt.scatter(y_test, y_pred, alpha=0.7)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("SVR Prediction vs Actual (Boston Housing)")
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.show()
