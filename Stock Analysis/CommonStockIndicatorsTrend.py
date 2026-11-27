# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 18:14:41 2024

@author: hp
"""

# 4 Common Stock Indicators Trend
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import warnings
warnings.filterwarnings("ignore")

# fix_yahoo_finance is used to fetch data 
import yfinance as yf
# yf.pdr_override()
# input
symbol = 'AAPL'
start = '2014-01-01'
end = '2018-12-31'

# Read data 
df = yf.download(symbol,start,end)

# View Columns
df.head()

import talib as ta
# Simple Moving Averages
# Moving averages is a "smooth" price data that is created in a single flowing line. 
# Therefore, the line represents the average price over a period of time. 
# Traders use the moving average to decides to determined the time frame in which he or she trades.
# On the other hand, investors use moving averages 
# for long-term trend and they use the 200-day, 100-day and 50-day simple moving average.

sma = ta.SMA(df['Adj Close'])
sma
plt.figure(figsize=(14,10))
plt.plot(df['Adj Close'])
plt.plot(sma.dropna(), label='SMA')
plt.legend(loc='best')
plt.title('SMA')
plt.xlabel('Date')
plt.ylabel('Price')
plt.show()

# RSI (Relative Strength Index)
# RSI is similar to oscillator because its movement that is between 0 and 100.

rsi = ta.RSI(df['Adj Close'], timeperiod=14)
rsi = rsi.dropna()
rsi
fig, ax = plt.subplots(figsize=(14,10))
plt.plot(df['Adj Close'])
plt.plot(rsi)
ax.axhline(y=80,color='r')
ax.axhline(y=20,color='r')
plt.text(s='Overbought', x=rsi.index[0], y=80, fontsize=14)
plt.text(s='OverSold', x=rsi.index[0], y=20, fontsize=14)
plt.legend()
p = plt.setp(ax.xaxis.get_majorticklabels(), rotation=90, fontsize=8)

# MACD (Moving Average Convergence Divergence)
# MACD is an oscillating indicator and it has trend-following and momentum indicator.

macd, macdsignal, macdhist = ta.MACD(df['Adj Close'], fastperiod=12, slowperiod=26, signalperiod=9)
macd = macd.dropna()
macd
fig, ax = plt.subplots(figsize=(14,10))
plt.plot(df['Adj Close'])
plt.plot(macd)
plt.plot(macdhist.dropna())
plt.plot(macdsignal.dropna())
ax.axhline(y=0,color='r', label='Base Line', linestyle='--')
plt.legend()
plt.show()

# On-Balance Volume (OBV)
# OBV is a valuable indicator that uses volumen information to created single line indicator. 
# On the other hand, the indicator is a measurement of cumulative buying 
# and selling pressure by adding the bolume on up days and minus volume on down days.

obv = ta.OBV(df['Adj Close'], df['Volume'])
obv
plt.subplots(figsize=(14,10))
plt.subplot(2, 1, 1)
plt.plot(df['Adj Close'], color ='g', label='Close')
plt.title('Closing Price')
plt.ylabel('Price')
plt.legend()

plt.subplot(2, 1, 2)
plt.plot(obv, '-', label='OBV')
plt.xlabel('Date')
plt.legend()

plt.show()
