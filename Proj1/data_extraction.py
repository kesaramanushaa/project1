import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

df=pd.read_csv("sample_energy.csv",parse_dates=['timestamp'])
# print(df.shape)
# print(df.head(10))
# print(df.tail(10))
# print(df.columns)
# print(df.dtypes)
# print(df.describe())
# print(df.describe().T)
# df.info()
# df.isnull()
# df.isnull().sum()
# df.isnull().count()

# df1=df['device']
# print(df1)

# df2=df.groupby('device')
# sorted_dev=sorted(df2.groups.keys())
# print(sorted_dev)

# filter=df[df['device']=='ac']
# print(filter)
print(df.head(3))
df['year']=df['timestamp'].dt.year
print(df.head(3))

df['houe']=df['timestamp'].dt.hour
df['day']=df['timestamp'].dt.day_name()
print(df.tail(5))
print(df.head(20))

df_groupbyhour=df.groupby(df['timestamp'].dt.hour)['usage_kwh'].sum()
print(df_groupbyhour)

df_groupbyDayname=df.groupby(df['timestamp'].dt.day_name())['usage_kwh'].sum()
print(df_groupbyDayname)

print(df['usage_kwh'].max())