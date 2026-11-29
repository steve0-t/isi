import pandas as pd
import numpy as np


titanic_data = pd.read_csv('data/titanic.txt')
titanic_y = np.array(titanic_data.survived)

# remove features that seems irelevant
titanic_reduced = titanic_data.drop(columns=["row.names",
                                             "survived",
                                             "name",
                                             "embarked",
                                             "home.dest",
                                             "room",
                                             "ticket",
                                             "boat"])
