import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("insurance.csv")
print(df)
print(df.shape)
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())