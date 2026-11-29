import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split


print("----------------------------- Dataframe ------------------------------")
# vytvorenie pomenovania stlpcov
column_values = ["number", "squares", "cubes"]


# dataframe "A"
# vytvorenie numpy pola
A_array = np.array([[1, 1, 1], [2, 4, 8], [3, 9, 27], [4, 16, 64]])
# vytvorenie zoznamu mien
A_index_values = ["first", "second", "third", "fourth"]
# vytvorenie samotneho dataframe
A_df = pd.DataFrame(data=A_array, index=A_index_values, columns=column_values)


# dataframe "B"
# vytvorenie numpy pola
B_array = np.array([[5, 25, 125], [6, 36, 216], [7, 49, 343]])
# vytvorenie zoznamu mien
B_index_values = ["fifth", "sixth", "seventh"]
# vytvorenie samotneho dataframe
B_df = pd.DataFrame(data=B_array, index=B_index_values, columns=column_values)


# Pozrite si obsah dataframe "A" a "B"
print(f"dataframe A :\n{A_df}")
print(f"dataframe B :\n{B_df}")


# 1) spojte dataframe A a B do jedneho dataframe "df"
df = pd.concat(objs=[A_df, B_df])
print(f"dataframe df :\n{df}")


# 2) do premennej "cubes" ulozte obsah stlpca "cubes" z "df")
cubes = df.get("cubes")


# 3) pomocou metody train_test_split rozdelte "df" a "cubes"
# prezrite si korespondujuce dvojice vysledku
# X_train <-> y_train
# X_test <-> y_test
X_train, X_test, y_train, y_test = train_test_split(df, cubes)
