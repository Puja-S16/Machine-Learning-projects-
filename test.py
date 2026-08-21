import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset('titanic')

df['age'] = df['age'].fillna(df['age'].mean())
#df['age'].fillna(df['age'].mean(), inplace=True)  # doesn't work

print(df.info())