

import pandas as pd

df = pd.read_csv('qtrSales.csv')

# print(df)

long_df = pd.melt(df, id_vars ='Product',
                  var_name = 'Quarter',
                  value_name = 'Sales')

print(long_df)