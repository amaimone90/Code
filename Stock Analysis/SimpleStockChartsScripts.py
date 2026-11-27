# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 13:56:21 2024

@author: hp
"""

# Library
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime as dt
from datetime import date
from datetime import datetime, timedelta

import warnings
warnings.filterwarnings("ignore")

# fix_yahoo_finance is used to fetch data 
import yfinance as yf
# yf.pdr_override()

# input
symbol = 'AAPL' # Pick Symbol
today = date.today()
six_months_ago = today - timedelta(days=182)  # approx. 6 months

# Format the date as a string
six_months_ago_str = six_months_ago.strftime('%Y-%m-%d')

start = six_months_ago_str
end = str(today)
df = yf.download(symbol,start,end)

# Plot Charts
plt.figure(figsize=(12,8))
plt.plot(df['Adj Close'])
plt.title("Stock Line Chart")
plt.legend(loc='best')
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()