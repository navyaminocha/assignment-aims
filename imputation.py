import pandas as pd
import numpy as np

df= pd.read_csv('titanic.csv')

#mean for age column
mean_ages= df['Age'].mean()
df['Age_mean']=df['Age'].fillna(mean_ages)

#mode for age column
mode_ages= df['Age'].mode()
df['Age_mode']=df['Age'].fillna(mode_ages[0])

#median for age column
median_ages= df['Age'].median()
df['Age_median']=df['Age'].fillna(median_ages)


print(df['Age','Age_mean','Age_median','Age_mode'])

df.to_csv("imputation.csv", index=False)


