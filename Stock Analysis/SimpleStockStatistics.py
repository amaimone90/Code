# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 13:39:07 2024

@author: hp
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

import math
from scipy.stats import norm

import warnings
warnings.filterwarnings("ignore") 

# fix_yahoo_finance is used to fetch data 
import yfinance as yf
# yf.pdr_override()

symbol = 'AAPL'
start = '2014-01-01'
end = '2019-01-01'

# Read data 
dataset = yf.download(symbol,start,end)

# View Columns
dataset.head()

# Stock Data Analysis

print("__________________Exploratory Data Analysis__________________")
print("Stock Data")
print('-'*60)
print("Dataset information") 
print(dataset.info(memory_usage='deep',verbose=False))
print('-'*60)
print(dataset.info())
print('-'*60)
print("Data type:")
print(dataset.dtypes)
print('-'*60)
print("Check unique values wihtout NaN")
print(dataset.nunique())
print('-'*60)
print("Data shape:")
print(dataset.shape)
print('-'*60)
print("Data columns Names:")
print(dataset.columns)
print('-'*60)
print("Check for NaNs:")
print(dataset.isnull().values.any())
print('-'*60)
print("Data Statistics Summary:")
print(dataset.describe())

# Calculate Stock Daily Returns
# Create Log Returns
dataset['Log_Returns'] = np.log(dataset['Adj Close'].shift(-1)) - np.log(dataset['Adj Close'])
# Histogram of Log Returns
mu = dataset['Log_Returns'].mean()
sigma = dataset['Log_Returns'].std(ddof=1)

density = pd.DataFrame()
density['x'] = np.arange(dataset['Log_Returns'].min()-0.01, dataset['Log_Returns'].max()+0.01, 0.001)
# density['pdf'] = norm.pdf(density['x'], mu, sigma)

dataset['Log_Returns'].hist(bins=50, figsize=(15, 8))
# plt.plot(density['x'], density['pdf'], color='red')

# Log return goes up and down during the period
dataset['Log_Returns'].plot(figsize=(20, 8))
plt.title("Stock Log Returns")
plt.axhline(0, color='red')
plt.ylabel('Log Returns')
plt.show()

# Calculate the probability of the stock price will drop over a certain percentage in a day
drops = [-0.01, -0.05, -0.10, -0.15, -0.20, -0.25, -0.30, -0.35, -0.40, -0.45, -0.50]
for d in drops:
    prob_returns = norm.cdf(d, mu, sigma)
    print('The Probability of', d, 'is', prob_returns)
    
prob_return = norm.cdf(-0.03, mu, sigma)
print('The Probability is ', prob_return)

# Calculate the probability of the stock price will drop over a certain percentage in a year
# There are 252 trading days in a year
# There are exactly 252 trading days in 2019. February has the fewest (19), and October the most (23), with an average of 21 per month, or 63 per quarter. Out of a possible 365 days, 104 days are weekend days (Saturday and Sunday) when the stock exchanges are closed.
# drop over 40% in 220 days
mu225 = 225*mu
sigma225 = (225**0.5) * sigma
print('The probability of dropping over 10% in 225 days is ', norm.cdf(-0.10, mu225, sigma225))

drops = [-0.01, -0.05, -0.10, -0.15, -0.20, -0.25, -0.30, -0.35, -0.40, -0.45, -0.50]
for d in drops:
    prob_returns = norm.cdf(d, mu225, sigma225)
    print('The Probability of dropping over', d,'% in 225 days is', round(prob_returns, 5))
    
# Value at risk(VaR)
VaR = norm.ppf(0.05, mu, sigma)
print('Stock value at risk ', VaR)

# Quatile 
# 5% quantile
print('5% quantile ', norm.ppf(0.05, mu, sigma))
# 95% quantile
print('95% quantile ', norm.ppf(0.95, mu, sigma))

# Calcuate the 25% and 75% Quantile of the stock's returns
# 25% quantile
q25 = norm.ppf(0.25, mu, sigma)
print('25% quantile ', q25)
# 75% quantile
q75 = norm.ppf(0.75, mu, sigma) 
print('75% quantile ', q75)

#  Calculate Test Statistics
# https://www.statisticshowto.datasciencecentral.com/standardized-test-statistic/
mu = dataset['Log_Returns'].mean()
sigma = dataset['Log_Returns'].std(ddof=1)
n = dataset['Log_Returns'].shape[0]

# if sample size n is large enough, we can use z-distribution, instead of t-distribtuion
# mu = 0 under the null hypothesis
zhat = (mu - 0)/(sigma/n**0.5)
print(zhat)

# Set decision criteria
# confidence level
alpha = 0.05

zleft = norm.ppf(alpha/2, 0, 1)
zright = -zleft  # z-distribution is symmetric 
print(zleft, zright)

# Decision to reject H0 or not
print('At significant level of {}, shall we reject: {}'.format(alpha, zhat>zright or zhat<zleft))

alpha = 0.05

zright = norm.ppf(1-alpha, 0, 1)
print(zright)
1.64485362695
print('At significant level of {}, shall we reject: {}'.format(alpha, zhat>zright))

# Test for p-value
p_value = 1 - norm.cdf(zhat, 0, 1)
print(p_value)
0.056155616634
print('At significant level of {}, shall we reject: {}'.format(alpha, p_value < alpha))

# Analysis of Variance Test (ANOVA)
# Analysis of Variance Test (ANOVA)
from scipy.stats import f_oneway

stat, p_value = f_oneway(dataset['Open'], dataset['Adj Close'], dataset['Volume'])
print('Analysis of Variance Test (ANOVA)')
print('-'*40)
print('Statistics=%.3f, p=%.3f' % (stat, p_value))
# interpret
alpha = 0.05
if p_value > alpha:
	print('Same distributions (fail to reject H0)')
else:
	print('Different distributions (reject H0)')