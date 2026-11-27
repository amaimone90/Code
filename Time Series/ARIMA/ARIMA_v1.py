# -*- coding: utf-8 -*-
"""
Created on Mon Sep 20 19:51:58 2021

@author: hp
"""
import os #provides functions for interacting with the operating system
import numpy as np 
import pandas as pd
from matplotlib import pyplot as plt
import seaborn as sns

%matplotlib inline

# To install sklearn type "pip install numpy scipy scikit-learn" to the anaconda terminal

# To change scientific numbers to float
np.set_printoptions(formatter={'float_kind':'{:f}'.format})

# Increases the size of sns plots
sns.set(rc={'figure.figsize':(8,6)})

#ARIMA
from statsmodels.tsa.arima_model import ARIMA
from statsmodels.tsa.api import ExponentialSmoothing, SimpleExpSmoothing, Holt

from sklearn.metrics import mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn import linear_model

pip install pmdarima
import pmdarima as pm
from pmdarima.model_selection import train_test_split

from fbprophet import Prophet

from pandas import to_datetime

import itertools
import warnings

import datetime
from datetime import datetime
warnings.filterwarnings('ignore')

# installing auto arima

# installing fbprophet
# pip install --user fbprophet
# !pip install --upgrade plotly

#################################################################################################################
################################ Getting the file from local CSV      ###########################################
#################################################################################################################

# Loading the data
# Changed raw_data in SQL_Query
SQL_Query = pd.read_csv(r'C:\Users\hp\Desktop\Python\Time Series\ARIMA\gdp_raw_data.csv', encoding='latin-1', header=None)
SQL_Query.columns = ['demo_ind','indicator','location','country','time','value','flag codes','flags']

# print the shape
print(raw_data.shape)

#runs the first 5 rows
raw_data.head()

# Checking for null values
SQL_Query.isnull().sum()

SQL_Query['indicator'][SQL_Query['value'].isnull()].unique()

# Deleting the NULL values
SQL_Query = SQL_Query.dropna(subset = ['value'])

# filtering out the last 2 columns
SQL_Query = SQL_Query[['demo_ind','indicator','location','country','time','value']]

# Checking for null values
SQL_Query.isnull().sum()

# Investigate all the elements whithin each Feature 

for column in SQL_Query:
    unique_vals = np.unique(SQL_Query[column])
    nr_values = len(unique_vals)
    if nr_values < 36:
        print('The number of values for feature {} :{} -- {}'.format(column, nr_values,unique_vals))
    else:
        print('The number of values for feature {} :{}'.format(column, nr_values))

# Filtering out the data we need - GDP per Capita
forecast_data = SQL_Query[SQL_Query['indicator'] == 'GDP per capita, PPP (current international $)']

forecast_data = forecast_data[~forecast_data['country'].isin(['Djibouti', 'South Sudan', 'Curaþao', 'Eritrea', 'Bermuda', 'Venezuela (Bolivarian Republic of)'])]

forecast_data.head()

# Limiting the columns we need
forecast_data = forecast_data[['country','time','value']]
forecast_data.head()

# Changing the time to date - Most Time Series Models require date structure
forecast_data['time'] = forecast_data['time'].astype(str) + '-01-01'
forecast_data['time'] = pd.to_datetime(forecast_data['time'])

forecast_data.head()

X_train = forecast_data[forecast_data['time'] < '2012-01-01']
X_valid = forecast_data[forecast_data['time'] >= '2011-01-01']

print('X_train Shape', X_train.shape)
print('X_Valid Shape', X_valid.shape)

X_train['time'].unique()

########################################################################################################
####################################### Running ARIMA on Australia #####################################
########################################################################################################

# filtering the train data
au = X_train[X_train['country'] == 'Australia']
au2 = au[['time', 'value']]

#filtering the valid data
au_v = X_valid[X_valid['country'] == 'Australia']
au_v2 = au_v[['time', 'value']]

# set the date into index
au2.set_index('time', inplace=True)
au_v2.set_index('time', inplace=True)

# Setting the Index for 6 years
index_7_years = pd.date_range(au2.index[-1], freq='AS', periods = 7) 

index_7_years

len(X_train['country'].unique())

# Running ARIMA with random numbers
model_arima = ARIMA(au2, order=(0,2,3)) # start 2-0-0 and move to the best
model_arima_fit = model_arima.fit(disp=-1)

# Saving ARIMA predictions
fcast1 = model_arima_fit.forecast(7)[0]

# Passing the same index as the others
fcast1 = pd.Series(fcast1, index=index_7_years)
fcast1 = fcast1.rename("Arima") 

# Ploting the predictions
fig, ax = plt.subplots(figsize=(15,5))
chart = sns.lineplot(x='time', y='value', data = au)
chart.set_title('AU')
fcast1.plot(ax=ax, color='red', marker="o", legend=True)
au_v2.plot(ax=ax, color='blue', marker="o", legend=True)

# Printing the AI
print('The MSE of ARIMA is:', mean_squared_error(au_v['value'].values, fcast1.values, squared=False))

###### Option 1: Finding the best value for ARIMA

import itertools
p=d=q=range(0,5)
pdq = list(itertools.product(p,d,q))

for param in pdq:
    try:
        model_arima = ARIMA(au2,order=param)
        model_arima_fit = model_arima.fit()
        print(param,model_arima_fit.aic)
    except:
        continue
    
# The Akaike information criterion (AIC) is an estimator of in-sample prediction error and thereby relative quality of
# statistical models for a given set of data

# It's like the mean squared error in Regression - The smaller the number, the better

###### Option 2: Auto ARIMA

# Running auto ARIMA 
auto_arima_model = pm.auto_arima(au2, seasonal=False, m=7)

# Read more about setting m
# https://alkaline-ml.com/pmdarima/tips_and_tricks.html

# make your forecasts
fcast2 = auto_arima_model.predict(7) 
fcast2 = pd.Series(fcast2, index=index_7_years)
fcast2 = fcast2.rename("Auto Arima")

# Ploting the predictions
fig, ax = plt.subplots(figsize=(15,5))
chart = sns.lineplot(x='time', y='value', data = au)
chart.set_title('AU')
fcast2.plot(ax=ax, color='red', marker="o", legend=True)
au_v2.plot(ax=ax, color='blue', marker="o", legend=True)

# Printing the AI
print('The RMSE of auto-arima is:', mean_squared_error(au_v['value'].values, fcast2.values, squared=False))