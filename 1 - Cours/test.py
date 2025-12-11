import pandas as pd

file_path = "/Users/alexandre/Documents/ecole/UTC/A24 - Shanghai/Advanced Data Analysis/1 - Cours/utseus-mobike-2016-cleaned.pk"

df = pd.read_pickle(file_path)
print(df.head())
