# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 14:07:37 2024

@author: hp
"""

# Simple Stock Analysis
# Stock analysis is the evaluation or examination of the stock market.
 # There are many trading tools to use to analysis stocks such as fundamental and technical analysis.
 # Fundamental analysis is more focused on data from the financial statements, economic reports, and company assets.
 # Technical analysis is based on the study of the past of historical price to predict the future price movement. 

# Simple stock is a basic stock analysis tutorial. There are 7 parts in this tutorial.

# Import Libraries
# Get data from Yahoo
# Analysis Data
# Understand the Data based on Statistics
# Calculate Prices
# Plot Charts
# Calculate Holding Period Return
# I. Import Libraries

# Libaries 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime as dt
from datetime import date
from datetime import datetime, timedelta

import warnings
warnings.filterwarnings("ignore")

from pandas_datareader import data as pdr
import yfinance as yf

# II. Get Data from Yahoo!

# This section we will pull the data from the website in Yahoo.
# We will be using the company of Apple and the symbol is 'AAPL'. 
# Also, we will have a starting date and ending date.

stock = 'AVGO'
start = '2024-01-01' 
end = '2026-11-20'
df = yf.download(stock,start,end)

df.head() # the first 5 rows
df.shape # (rows, columns)
df.columns # Shows names of columns
df.dtypes # Shows data types

df.info() # Shows information about DataFrame
df.describe() # Shows summary statistics based on stock data 

# IV. Understand the Data based on Statistics

# We will be using "Adj. Closing" price to find the minimum, maximum, average and standard deviation prices. 
# The reason we are using "Adj. Closing" because is mostly use for historical returns. 
# Also, the Adjusting Prices is change where the stock was accounts for the dividend and splits. 
# However, the "Closing" price was not including with dividend and splits.

# Use only Adj. Closing
# Find the minimum
df['Close'].min()
# Find the maximum
df['Close'].max()
# Find the average
df['Close'].mean()
# Find the standard deviation
df['Close'].std()
# V. Calculate the Prices

# This section, we will be calculating the daily returns, log returns, 
# and other technical indicators such as 
# RSI(Relative Strength Index), MA(Moving Average), SMA(Simple Moving Averga), 
# EMA(Exponential Moving Average), 
# and VWAP(Voume Weighted Average Price).
# Also, we will calculate drawdowns.

# Daily Returns
# Formula: (Today Price / Yesterday Price) - 1 
df['Daily_Returns'] = df['Close'].shift(1) / df['Close']  - 1
df['Daily_Returns'].head()

# Another way of calculating Daily Returns in simple way
DR = df['Close'].pct_change(1) # 1 is for "One Day" in the past
DR.head()

# Log Returns
# Formula: log(Today Price/ Yesterday Price)
df['Log_Returns'] = np.log(df['Close']) - np.log(df['Close'].shift(1))

# In this part of this section, we will be using the library of technical analysis. 
# This packages has many different types of technical indicators. 
# However, it does not have every single technical indicators. 
# We do not need to do calculation since the library has done it for us. 
# https://mrjbq7.github.io/ta-lib/doc_index.html

##############################################################################
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%% NEED TO FIX %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
##############################################################################

import talib as ta

# Creating Indicators
n=30 # number of periods

# RSI(Relative Strength Index)
# RSI is technical analysis indicator
# https://www.investopedia.com/terms/r/rsi.asp
df['RSI']=ta.RSI(np.array(df['Adj Close'].shift(1)), timeperiod=n)

# MA(Moving Average)
# https://www.investopedia.com/terms/m/movingaverage.asp
df['MA']=ta.MA(np.array(df['Adj Close'].shift(1)), timeperiod=n, matype=0)

# SMA(Simple Moving Average)
# https://www.investopedia.com/terms/s/sma.asp
df['SMA']=ta.SMA(np.array(df['Adj Close'].shift(1)))

# EMA(Exponential Moving Average)
# https://www.investopedia.com/terms/e/ema.asp
df['EMA']=ta.EMA(np.array(df['Adj Close'].shift(1)), timeperiod=n)
# Volume Weighted Average Price - VWAP
# http://stockcharts.com/school/doku.php?id=chart_school:technical_indicators:vwap_intraday
df['VWAP'] = round(np.cumsum(df['Volume']*(df['High']+df['Low'])/2) / np.cumsum(df['Volume']), 2)
df.head()

# Drawdown
# Drawdown shows the decline price since the stock began trading
# https://www.investopedia.com/terms/d/drawdown.asp
# There are 252 trading day in a year
window = 252

# Calculate the maximum drawdown
# Use the min_period of 1 (1 is the least valid observations) for the first 252 day in the data
Maximum_Drawdown = df['Adj Close'].rolling(window, min_periods=1).max()
Daily_Drawdown = df['Adj Close']/Maximum_Drawdown - 1.0

# Calculate the negative drawdown
Negative_Drawdown = Daily_Drawdown.rolling(window, min_periods=1).min()
# VI. Plot Charts

# Plot Simple Line Chart
# Plot Adj Close

plt.figure(figsize=(16,10))
df['Adj Close'].plot(grid=True)
plt.title("Stock Adj Close Price", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price",fontsize=12)
plt.show()

# Plot High, Low, Adj Close
df[['High', 'Low', 'Adj Close']].plot(figsize=(16,10), grid=True)
plt.title("Stock Adj Close Price", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price", fontsize=12)
plt.show()

# Plot Daily Returns
df['Daily_Returns'].plot(figsize=(12,6))
plt.title("Daily Returns",fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price", fontsize=12)
plt.show()

# Plot Log Returns
df['Log_Returns'].plot(figsize=(12,6))
plt.title("Log Returns", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price", fontsize=12)
plt.show()

# Histogram of Daily Returns
# Histogram is distribution of numerical data and has a rectangle whose area is prportional to the frequency of a variable. 
plt.figure(figsize=(16,10))
plt.hist(df['Daily_Returns'].dropna(), bins=100, label='Daily Returns data') # Drop NaN
plt.title("Histogram of Daily Returns", fontsize=18, fontweight='bold')
plt.axvline(df['Daily_Returns'].mean(), color='r', linestyle='dashed', linewidth=2) # Shows the average line
plt.xlabel("Probability", fontsize=12)
plt.ylabel("Daily Returns", fontsize=12)
plt.show()

# Plot Drawdown
plt.figure(figsize=(16,10))
Daily_Drawdown.plot()
Negative_Drawdown.plot(color='r',grid=True) 
plt.title("Maximum Drawdown", fontsize=18, fontweight='bold')
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price", fontsize=12)
plt.show()

# VII. Holding Period Return(HPR)

# Holding period return (HPR) is the rate of return on an individual stocks 
# or portfolio over the whole period during the time it was held 
# and it a measurement of investment performance.

# https://www.investopedia.com/exam-guide/series-65/quantitative-methods/holding-period-return.asp
# Formula: (Ending Value of Investment + Dividend - Beginning Value of Investment) / Beginning Value of Investment
# To get dividend in Yahoo!
DIV = pdr.get_data_yahoo(stock, start, end, actions='only')

# See how much dividends and splits was given during the time period
DIV
# Add all the dividend
Total_Dividend = DIV['value'].sum()
Total_Dividend

# You invest beginning 2015 and sold it end of 2017
HPR = (df['Adj Close'][502] + Total_Dividend - df['Adj Close'][0]) / df['Adj Close'][0]
HPR

# You can use round for 4 decimal points
print('Holding Period Return: ', str(round(HPR,4)*100)+"%")

# We going to pick another stocks that is Microsoft and we will compare it to Apple.

MSFT =  pdr.get_data_yahoo('MSFT', start, end)['Adj Close'] # Use Adj Close only
MSFT_DIV = pdr.get_data_yahoo('MSFT', start, end, actions='only')
MSFT.head() # Shows only Date and Adj Close

MSFT_DIV # Shows how much dividend was given

MSFT_Dividend = MSFT_DIV['value'].sum()
MSFT_Dividend

# You invest beginning 2015 and sold it end of 2017
MSFT_HPR = (MSFT[502] + Total_Dividend - MSFT[0]) / MSFT[0]
MSFT_HPR
# You can use round for 4 decimal points
print('Apple Holding Period Return: ', str(round(HPR,4)*100)+"%")
print('Microsoft Holding Period Return: ', str(round(MSFT_HPR,4)*100)+"%")

# Microsoft Holding Period Return:  72.95%
# In the conclusion, we use 2 stocks to compare holding period return. 
# Therefore, Microsoft had higher holding period return than Apple. 
# Therefore, I would invest in Microsoft based on the stock analysis. 
# However, if you comparing 2 stocks or 2 portfolio. 
# You would pick the ones with the highest rate of return.
