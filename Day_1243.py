
import polars as pl

df = pl.DataFrame({
    'Name': ['John', 'Sarah', 'Mike'],
    'Age': [25, 30, 35],
    'Salary': [50000, 60000, 70000]
})

df2 = df.select(pl.col(['Name', 'Salary']))

print(df2)