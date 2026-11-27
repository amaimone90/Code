# -*- coding: utf-8 -*-
"""
Created on Mon Sep 20 15:44:25 2021

@author: hp
"""

import os, pandas as pd, matplotlib.pyplot as plt, numpy as np
%matplotlib inline

os.chdir(r'C:\Users\hp\Desktop\Python\Time Series\Analysis and Forecasting Project')

f_birth = pd.read_csv('Births2015.csv', parse_dates=['date'], index_col=['date'], squeeze=True)['births']

f_birth.tail()
f_birth.describe()

f_birth.plot()
f_birth_mean = f_birth.rolling(window=5).mean()
f_birth_mean.plot()

value = pd.DataFrame(series_values)
series_values = f_birth.values
birth_df = pd.concat([value,value.shift(1)],axis=1)
birth_df.columns = ['actual_births','forecast_birth']

from sklearn.metrics import mean_squared_error
birth_test = birth_df[1:]
birth_error = mean_squared_error(birth_test.actual_births,birth_test.forecast_birth)
np.sqrt(birth_error)

from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# ARIMA(p, d, q)

# d = order of differentiation

# plot_acf is to identify Q = order of moving average

plot_acf(f_birth)

# plot_pacf is to identify P = autoregressive lags order

plot_pacf(f_birth)

# Train and Test

f_birth.size

birth_train = f_birth[:330]
birth_test = f_birth[330:]

from statsmodels.tsa.arima_model import ARIMA

birth_model = ARIMA(birth_train, order=(1,0,1))
birth_model_fit = birth_model.fit()
birth_model_fit.aic
birth_forecast = birth_model_fit.forecast(steps = 35)[0]
birth_forecast
birth_test
np.sqrt(mean_squared_error(birth_test,birth_forecast))
