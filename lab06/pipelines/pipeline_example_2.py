import numpy as np
from sklearn import datasets
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. Load iris data
iris = datasets.load_iris()
X = iris.data
y = iris.target

# 2. Intentionally damage data (add NaNs)
masking_array = np.random.binomial(1, 0.25, X.shape).astype(bool)
X[masking_array] = np.nan

# 3. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 4. Define base pipeline
pipe = Pipeline([
    ('imputer', SimpleImputer()),
    ('scaler', MinMaxScaler()),  # placeholder, can be replaced
    ('clf', DecisionTreeClassifier())  # placeholder for model
])

# 5. Define parameter grids for multiple models
param_grid = [
    # --- Decision Tree ---
    {
        'imputer__strategy': ['mean', 'median'],
        'scaler': [MinMaxScaler(), StandardScaler(), None],
        'clf': [DecisionTreeClassifier()],
        'clf__criterion': ['gini', 'entropy', 'log_loss'],
        'clf__max_depth': [None, 3, 5, 8, 10, 15],
        'clf__min_samples_split': [2, 5, 8, 10, 15],
        'clf__min_samples_leaf': [1, 2, 4, 6, 8],
    },
    # --- Logistic Regression ---
    {
        'imputer__strategy': ['mean', 'median'],
        'scaler': [MinMaxScaler(), StandardScaler()],
        'clf': [LogisticRegression(max_iter=200)],
        'clf__C': [0.001, 0.1, 1.0, 10.0],
        'clf__solver': ['liblinear', 'lbfgs'],
        'clf__penalty': ['l2']
    }
]

# 6. Grid search
grid = GridSearchCV(pipe, param_grid, cv=5, n_jobs=-1)
grid.fit(X_train, y_train)

# 7. Evaluate
best_model = grid.best_estimator_
y_pred = best_model.predict(X_test)

print("Best model type:", type(best_model.named_steps['clf']).__name__)
print("Best parameters:", grid.best_params_)
print("Best CV score:", grid.best_score_)
print("Test accuracy:", accuracy_score(y_test, y_pred))
