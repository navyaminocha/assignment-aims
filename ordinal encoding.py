import pandas as pd
import numpy as np
df= pd.read_csv('titanic.csv')

mapping= {
    'S':0,
    'C':1,
    'Q':2,
}

column= df['Embarked']

encoded_values= []
for value in column:
    if value in mapping:
        encoded_values.append(mapping[value])
    else:
        encoded_values.append(-1)
df['Embarked encoded']= encoded_values

print(df[['Embarked', 'Embarked encoded']])
