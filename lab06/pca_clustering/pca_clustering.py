# -*- coding: utf-8 -*-
"""
Created on Thu Sep 22 11:00:21 2022

@author: Marek
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# loading market research data
data = pd.read_csv('market_research.csv')
# show data head - data have 23 columns
print(data.head())



# distortion (skreslenie) to number of clusters 
# elbow method runs through possible number of clusters 
# number of c. where the distortion is significant but the next iterations should be chosen
distortions = []
for i in range(1, 11):
    km = KMeans(n_clusters=i)
    km.fit(data)
    distortions.append(km.inertia_)
plt.plot(range(1, 11), distortions, marker='o')
plt.xlabel('# of clusters')
plt.ylabel('Distortion')
plt.title("Distortion to # of clusters without dim. reduction")
plt.tight_layout()
plt.show()

# cluster without dimensionality reduction, number of clusters = 4
km = KMeans(n_clusters=3)
y_km = km.fit_predict(data)

# plot according to randomly selected three features
x = data["Education"]
y = data["Income"]
z = data["Age"]


ax = plt.axes(projection='3d')

ax.scatter(x[y_km == 0],
            y[y_km == 0],
            z[y_km == 0],
            c='r',
            marker='s',
            label='0')

ax.scatter(x[y_km == 1],
            y[y_km == 1],
            z[y_km == 1],
            c='g',
            marker='s',
            label='0')

ax.scatter(x[y_km == 2],
            y[y_km == 2],
            z[y_km == 2],
            c='b',
            marker='s',
            label='0')

ax.set_xlabel("Education")
ax.set_ylabel("Income")
ax.set_zlabel("Age")

plt.show()

# introduce PCA to reduce dimensionality, name the columns col1, col2 and col3

pca = PCA(n_components=3)
pca.fit(data)
data_reduced = pd.DataFrame(pca.transform(data), columns=(["col1","col2", "col3"]))

x = data_reduced["col1"]
y = data_reduced["col2"]
z = data_reduced["col3"]

ax = plt.axes(projection='3d')
ax.scatter(x,y,z)
ax.set_xlabel("col1")
ax.set_ylabel("col2")
ax.set_zlabel("col3")
plt.show()

# distortion (skreslenie) to number of clusters 
# elbow method runs through possible number of clusters 
# number of c. where the distortion is significant but the next iterations should be chosen
distortions = []
for i in range(1, 11):
    km = KMeans(n_clusters=i)
    km.fit(data_reduced)
    distortions.append(km.inertia_)
plt.plot(range(1, 11), distortions, marker='o')
plt.xlabel('# of clusters')
plt.ylabel('Distortion')
plt.title("Distortion to # of clusters with dim. reduction")
plt.tight_layout()
plt.show()

# and cluster the data with reduced dim.
km = KMeans(n_clusters=3)
y_km = km.fit_predict(data_reduced)


ax = plt.axes(projection='3d')

ax.scatter(x[y_km == 0],
            y[y_km == 0],
            z[y_km == 0],
            c='r',
            marker='s',
            label='0')

ax.scatter(x[y_km == 1],
            y[y_km == 1],
            z[y_km == 1],
            c='g',
            marker='s',
            label='0')

ax.scatter(x[y_km == 2],
            y[y_km == 2],
            z[y_km == 2],
            c='b',
            marker='s',
            label='0')



ax.set_xlabel("col1")
ax.set_ylabel("col2")
ax.set_zlabel("col3")

plt.show()