# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 18:19:14 2024

@author: hp
"""

# Simple Stock Signals
# This simple tutorial, we will add buy and sell signals.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import warnings
warnings.filterwarnings("ignore")

# fix_yahoo_finance is used to fetch data 
import yfinance as yf
# yf.pdr_override()
# input
symbol = 'SMR'
start = '2022-01-01'
end = '2024-10-19'

# Read data 
df = yf.download(symbol,start,end)

# View Columns
df.head()

df.describe()

# Stock Info
stockInfo = yf.Ticker(symbol).info

# P/E
stockInfo['trailingPE']

# Create Rules, the max is 34.13 and the min is 1.61
high = 30
low = 15
# As default, set everything to 0
df['Signal'] = 0
 
# If stock is more than 30, and we set the signal to -1 which means: 'short'
df.loc[df['Adj Close'] > high, 'Signal'] = -1
 
# If stock is less than 15, and we set the signal to 1 which means: 'long'
df.loc[df['Adj Close'] < low, 'Signal'] = 1
 
buys = df.loc[:,'Signal'] == 1
sells = df.loc[:,'Signal'] == -1

plt.figure(figsize=(16,8))
plt.plot(df.index.values, df['Adj Close'].values, label='Closing')
plt.plot(sells.index.values, df['Adj Close'].values,'v', markersize=8, color='r', label='Short')
plt.plot(buys.index.values, df['Adj Close'].values, '^', markersize=8, color='g', label='Long')
plt.title(symbol + ' signals')
plt.ylabel('Price')
plt.xlabel('Date')
plt.legend(loc='best')
plt.show()
