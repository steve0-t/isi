# Get familiar with Titanic dataset/

import pandas as pd
import numpy as np


titanic_data = pd.read_csv('data/titanic.txt')
titanic_y = np.array(titanic_data.survived)
