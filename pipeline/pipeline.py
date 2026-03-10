import sys
import pandas as pd


print('arguments', sys.argv)

month=int(sys.argv[1])

print(f"Hello pipeline, month = {month}")

df = pd.DataFrame({"day": [1, 2, 3], "value": [4, 5, 6]})
df['month'] = month
df.to_parquet(f"output_month_{sys.argv[1]}.parquet", index=False)
print(df.head())