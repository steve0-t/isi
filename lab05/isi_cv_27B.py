from sklearn import datasets
import numpy as np
import itertools as it
from sklearn.tree import DecisionTreeClassifier
from matplotlib import pyplot as plt
from matplotlib import cm

# Generate the dataset
X, y = datasets.make_classification(n_samples=2000, n_features=10)

# Define the parameters to test
criteria = ['gini', 'entropy']  # List to maintain order
max_features = ['sqrt', 'log2', None]  # List for max_features

# Create the parameter space
parameter_space = it.product(criteria, max_features)

# Randomly split the dataset into train and test
train_set = np.random.choice([True, False], size=len(y))

# Store the accuracies for each combination
accuracies = {}

# Train and evaluate models for each parameter combination
for criterion, max_feature in parameter_space:
    dt = DecisionTreeClassifier(criterion=criterion, max_features=max_feature)
    
    dt.fit(X[train_set], y[train_set])
    
    accuracies[(criterion, max_feature)] = (dt.predict(X[~train_set]) == y[~train_set]).mean()

# Plotting the results
cmap = cm.RdBu_r
f, ax = plt.subplots(figsize=(7, 4))

# Set the correct number of ticks based on the criteria and max_features sizes
ax.set_xticks(np.arange(len(criteria)))
ax.set_yticks(np.arange(len(max_features)))

# Set the tick labels for x and y axes
ax.set_xticklabels(criteria)  # No leading empty string
ax.set_yticklabels([str(f) for f in max_features])

# Prepare plot array
plot_array = []
for max_feature in max_features:
    m = []
    for criterion in criteria:
        m.append(accuracies[(criterion, max_feature)])
    plot_array.append(m)

# Convert accuracies to list and find min/max
accuracy_values = list(accuracies.values())
vmin = np.min(accuracy_values) - 0.001
vmax = np.max(accuracy_values) + 0.001

# Display the heatmap
colors = ax.matshow(plot_array, vmin=vmin, vmax=vmax, cmap=cmap)
f.colorbar(colors)

plt.show()
