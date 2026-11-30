
import polars as pl

df = pl.read_csv('plUnq.csv')
print(df)
df2 = df.unique(subset=['Name'],
                keep='last')

print(df2)