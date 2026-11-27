# -*- coding: utf-8 -*-
"""
Created on Sat Oct  5 11:14:51 2024

@author: hp
"""

# Yahoo Finance and API Call

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import warnings
warnings.filterwarnings("ignore")
# fix_yahoo_finance is used to fetch data 
import yfinance as yf

symbol = 'AAPL'
start = '2024-06-01'
end = '2024-10-06'
# Read data 
df = yf.download(symbol,start,end)

# Only keep close columns 
df.head()

# Date becomes a columns
df = df.copy() # Copy the original data
dfn = df.reset_index()
dfn.head()

# Add Year, Month, Day
df['Year'] = df.index.year
df['Month'] = df.index.month
df['Day'] = df.index.day

# Convert to Daily
daily = df.copy()
daily = daily.resample('D').last()
daily.head()

# Convert Daily to Weekly
weekly = df.copy()
weekly = weekly.resample('W').last()
weekly.head()

# Convert Daily to Yearly
yearly = df.copy()
yearly = yearly.asfreq('BY') # Use Business Year - 'BY'
yearly.head()

# Choose Particular Year to analyze
monthly = df.copy()
monthly = monthly.reset_index()
y2017 = monthly[monthly['Date'].dt.year==2017]
y2017

month_name = df.copy()
# Convert Daily to Monthly
month_name = month_name.asfreq('M')
month_name['Month_Name'] = month_name.index.month
month_name.head()

# Pivot Table Date
df_months = pd.pivot_table(df, index=df.index.month, columns=df.index.year, values = 'Adj Close') # each months 
df_months

df_days = pd.pivot_table(df, index=df.index.day, columns=df.index.year, values = 'Adj Close') # daily for one whole months
df_days

df_all_columns = pd.pivot_table(df, index=df.index.month, columns=df.index.year)
df_all_columns

stock_data = df.copy()

stock_data['Year'] = df.index.year
stock_data['Month'] = df.index.month
stock_data['Day'] = df.index.day
stock_data['Week_Day'] = df.index.dayofweek
stock_data['Week_Day_Name'] = df.index.strftime('%A')
stock_data.tail(10)

approach1 = stock_data.groupby(['Year', 'Month']).first()['Adj Close']
approach1.tail(12)

approach2 = stock_data.groupby(['Year', 'Day']).first()['Adj Close']
approach2.tail(12)

# Convert Date to String
string_date = df.copy()
string_date['Date'] = string_date.index
string_date.head()

string_date['Date'] = string_date['Date'].dt.strftime("%Y%m%d").astype(int)
# Convert Date to Numbers
string_date.head()

# Line Charts
plt.figure(figsize=(12,8))
plt.plot(df['Adj Close'])
plt.title("Stock Line Chart")
plt.legend(loc='best')
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()

# Open High Low Close Bar Stock Chart (OHLC)

# import plotly.plotly as py
# import plotly.graph_objs as go
# from plotly.offline import init_notebook_mode, iplot

# # Plot OHLC Bar Chart
# trace = go.Ohlc(x=df['12-2018'].index,
#                 open=df['12-2018'].Open,
#                 high=df['12-2018'].High,
#                 low=df['12-2018'].Low,
#                 close=df['12-2018'].Close)
# data = [trace]
# iplot(data, filename='simple_ohlc')

# py.iplot(data)

# Japanese Candlesticks Charts
import mplfinance as mpf

mpf.plot(df)

daily = df.copy()
daily.index.name = 'Date'
daily.shape
daily.head(3)
daily.tail(3)

mpf.plot(daily)

mpf.plot(daily,type='candle')

mpf.plot(daily,type='line')

# year.index.name = 'Date'
# mpf.plot(year,type='renko')

# mpf.plot(year,type='pnf')

mpf.plot(daily,type='ohlc',mav=4)

mpf.plot(daily,type='candle',mav=(3,6,9))

mpf.plot(daily,type='candle',mav=(3,6,9),volume=True)

mpf.plot(daily,type='candle',mav=(3,6,9),volume=True,show_nontrading=True)

# intraday = pd.read_csv('examples/data/SP500_NOV2019_IDay.csv',index_col=0,parse_dates=True)
# intraday = intraday.drop('Volume',axis=1) # Volume is zero anyway for this intraday data set
# intraday.index.name = 'Date'
# intraday.shape
# intraday.head(3)
# intraday.tail(3)

# iday = intraday.loc['2019-11-06 15:00':'2019-11-06 16:00',:]
# mpf.plot(iday,type='candle',mav=(7,12))

# iday = intraday.loc['2019-11-05':'2019-11-06',:]
# mpf.plot(iday,type='candle')

# mpf.plot(iday,type='candle',show_nontrading=True)

# mpf.plot(intraday,type='ohlc',show_nontrading=True)

# mpf.plot(intraday,type='line') 

# df = pd.read_csv('examples/data/yahoofinance-SPY-20080101-20180101.csv',index_col=0,parse_dates=True)
# df.shape
# df.head(3)
# df.tail(3)

# mpf.plot(df[700:850],type='bars',volume=True,mav=(20,40))
