import pandas as pd

file_path = "/Users/alexandre/Documents/ecole/UTC/A24 - Shanghai/Advanced Data Analysis/3 - Cours/Text_GOT/GOT1.txt"

df = pd.read_csv(file_path, sep='\\t', on_bad_lines='skip')


print(df.head())