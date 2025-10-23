import pandas as pd
import numpy as np

df= pd.read_csv('titanic.csv')

element= ['S','C','Q']

column= df['Embarked']


column1=[]
column2=[]
column3=[]

for value in column:
    if value=='S':
        column1.append(1)
    else:
        column1.append(0)
    if value=='C':
        column2.append(1)
    else:
        column2.append(0)
    if value=='Q':
        column3.append(1)
    else:
        column3.append(0) 

   
df['Embarked S']= column1
df['Embarked C']= column2
df['Embarked Q']= column3

print(df[['Embarked','Embarked S','Embarked C', 'Embarked Q' ]])     