import numpy as np
from sklearn import preprocessing
from sklearn import datasets

import pandas as pd
data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
data = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
target = raw_df.values[1::2, 2]
X = data

print(X[:, :3].mean(axis=0))
print(X[:, :3].std(axis=0))
