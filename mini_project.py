
Paste this cleaned, runnable code (based on your PDF):

```python
import pandas as pd
import numpy as np

# Task 1: Create a pandas series from a range
def range_series(start=1, end=10):
    return pd.Series(range(start, end + 1))

# Task 2: Sum n NumPy arrays
def sum_arrays(*arrays):
    return np.sum(arrays, axis=0)

# Task 3: Create a pandas DataFrame from lists
def create_dataframe(keys, values):
    return pd.DataFrame(values, columns=keys)

# Task 4: Concatenate two DataFrames
def concat_dataframes(df1, df2):
    return pd.concat([df1, df2]).reset_index(drop=True)

# Task 5: Load CSV and print statistics
def load_cars_data(path="cars.csv"):
    df = pd.read_csv(path)
    return df.describe()

# Task 6: Find the column with the highest correlation
def get_max_correlated_column(column_name, data):
    corr_matrix = data.corr(numeric_only=True)
    max_corr_column = corr_matrix[column_name].abs().sort_values(ascending=False).index[1]
    return max_corr_column


# --------- Sample Tests ---------
if __name__ == "__main__":
    print("Range Series:")
    print(range_series())
    print(range_series(5))
    print(range_series(5, 15))

    print("\nSum Arrays:")
    a1 = np.array([1, 2, 3])
    a2 = np.array([4, 5, 6])
    print(sum_arrays(a1, a2))

    print("\nCreate DataFrame:")
    keys = ["one", "two"]
    values = [["x", "y"], ["a", "b"]]
    df1 = create_dataframe(keys, values)
    print(df1)

    print("\nConcatenate DataFrames:")
    df2 = create_dataframe(keys, [["c", "d"], ["e", "f"]])
    print(concat_dataframes(df1, df2))

    # Note: The following requires cars.csv to be present
    # print(load_cars_data("cars.csv"))
    # cars_df = pd.read_csv("cars.csv")
    # print(get_max_correlated_column("mpg", cars_df))
