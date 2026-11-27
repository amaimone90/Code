# -*- coding: utf-8 -*-
"""
Created on Sun Sep 19 13:01:30 2021

@author: hp
"""

import os, pandas as pd, numpy as np, matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller

os.chdir(r'C:\Users\hp\Desktop\Python\ARIMA')

df = pd.read_csv('OnlineRetail.csv', parse_dates=['InvoiceDate'], index_col=['InvoiceDate'], encoding=('unicode_escape'))
#df = pd.read
df['StockCode'].value_counts()
ts = df[df['StockCode']=='85123A']
ts = ts[['Quantity']]
ts = ts['Quantity'].resample('D').sum()
ts.plot()

# Stationarity Check

decomposition = sm.tsa.seasonal_decompose(ts, model='additive')
fig = decomposition.plot()
plt.show()

adftest = adfuller(ts)
print('p-value of adfuller test is', adftest[1])

# ARIMA Model Building

len(ts)
train = ts[:int(len(ts)*0.7)]
test = ts[261:]

# Build ARIMA Model

from statsmodels.tsa.arima_model import ARIMA
from sklearn.metrics import mean_squared_error


model = ARIMA(train, order = (0,0,1)).fit()
pred = model.predict(start=len(train), end=(len(ts)-1))

test.mean(), np.sqrt(test.var())

train.plot(legend=True,label='Train', figsize=(10,6))
test.plot(legend=True,label='Test')
pred.plot(legend=True,label='predictionARIMA')

final_model = ARIMA(ts, order=(0,0,1)).fit()
prediction = final_model.predict(len(ts),len(ts)+6)
ts.plot(legend=True, label = 'Train', figsize=(10,6))
prediction.plot(legend = True, label = 'prediction')

# How to get ARIMA hyperparameters p, d and q

import itertools

p = range(0,8)
d = range(0,8)
q = range(0,2)

pdq_combinations = list(itertools.product(p,d,q))
len(pdq_combinations)
rmse = []
order1 = []

for pdq in pdq_combinations:
    try:
        model = ARIMA(train,order=pdq).fit()
        pred = model.predict(start = len(train), end = (len(ts)-1))
        error = np.sqrt(mean_squared_error(test,pred))
        order1.append(pdq)
        rmse.append(error)
    except:
        continue

results = pd.DataFrame(index=order1,data=rmse, columns=['RMSE'])
