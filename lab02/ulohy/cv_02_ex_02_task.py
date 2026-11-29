from sklearn import datasets
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

import random
import operator

# generate a synthetic dataset
X, y = datasets.make_classification(
    n_samples=1000, n_features=3, n_redundant=0, random_state=1
)

# TODO:
# 1. perform classification using DecisionTreeClassifier
# 2. calculate accuracy of classification

generated_states: list[int] = []
unsorted_dict: dict[int, int] = {}

for i in range(20):
    random_statae_ = random.randint(a=1, b=25)
    if random_statae_ in generated_states:
        counter = 0
        while counter < 15:
            random_statae_ = random.randint(a=1, b=25)
            counter += 1
    generated_states.append(random_statae_)

    dts = DecisionTreeClassifier(random_state=3)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, random_state=random_statae_, test_size=0.25
    )

    dts.fit(X=X_train, y=y_train)

    y_predict = dts.predict(X=X_test)

    accuracy_score_ = accuracy_score(y_test, y_predict)
    unsorted_dict[random_statae_] = accuracy_score_

    # print("random state:", random_statae_)
    # print("accuraccy:", accuracy_score)
    # print("\n")

sorted_dict = sorted(unsorted_dict.items(), key=operator.itemgetter(1), reverse=True)

for key, val in sorted_dict:
    print(f"rng state {key}: {val}")
