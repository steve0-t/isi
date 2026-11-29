import numpy as np
from sklearn import datasets
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import random
import operator
import time


# 200 features, only 5 informative
X, y = datasets.make_classification(
    n_samples=750, n_features=200, n_informative=5, random_state=29
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0
)

# baseline: decision tree with default parameters
dt = DecisionTreeClassifier(random_state=0)
dt.fit(X_train, y_train)
preds = dt.predict(X_test)

print("Prediction accuracy:", (y_test == preds).mean())

# TODO:
# 1. try different values of max_depth (e.g. 1-20) and print the accuracy for each
# 2. try other parameters (see documentation): min_samples_leaf, min_samples_split, criterion
# 3. find the combination with the highest accuracy and compare it with the baseline above

random.seed(time.time_ns())

generated_states: list[int] = []
unsorted_dict: dict[int, int] = {}

for i in range(20):
    rng_value = random.randint(a=1, b=90)
    if rng_value in generated_states:
        counter = 0
        while counter < 15:
            rng_value = random.randint(a=1, b=90)
            counter += 1
    generated_states.append(rng_value)

    dts = DecisionTreeClassifier(
        random_state=0,
        max_depth=1,
        min_samples_leaf=78,
    )
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, random_state=78, test_size=0.25
    )

    dts.fit(X=X_train, y=y_train)

    y_predict = dts.predict(X=X_test)

    accuracy_score_ = accuracy_score(y_test, y_predict)
    unsorted_dict[rng_value] = accuracy_score_

    # print("random state:", rng_value)
    # print("accuraccy:", accuracy_score)
    # print("\n")

sorted_dict = sorted(unsorted_dict.items(), key=operator.itemgetter(1), reverse=True)
for key, val in sorted_dict:
    print(f"rng value {key}: {val}")
