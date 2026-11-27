# -*- coding: utf-8 -*-
"""
Created on Fri Oct 11 00:20:29 2024

@author: hp
"""

# Portfolio Analysis

# Initial imports:
import pandas as pd
import numpy as np
import datetime as dt
from pathlib import Path
# %matplotlib inline
from matplotlib import pyplot as plt

import yfinance as yf

# S&P 500 = ^GSPC
# PLTR = Palantir Technologies Inc.
# SMMT = Summit Therapeutics Inc.
# WMT = Walmart Inc.
ids = ['PLTR', 'SMMT', 'NVDQ', 'NVDX', 'GOOG']

# Start and end dates
start = '2024-06-01'
end = '2024-10-12'

# Dictionary to hold dataframes
dfPrices = {}

# Download and store data
for symbol in ids:
    # Get Close Price
    dfStockPrice = yf.download(symbol, start=start, end=end).Close
    dfPrices[symbol] = dfStockPrice

# Convert to a DataFrame with multi-level columns
dfPrices_combined = pd.concat(dfPrices, axis=1)

print(dfPrices_combined)

# Portfolio Returns
dfPortRets = dfPrices_combined.pct_change()

# Drop Nas
dfPortRets.dropna(inplace=True)


# Data Cleaning
# Investment Management Firm Returns:
# Read-in returns dataframe and set index as "Date":
# whale_returns_csv = Path("CSVs/whale_returns.csv")
# whale_returns_df = pd.read_csv(whale_returns_csv, index_col="Date", parse_dates=True, infer_datetime_format=True)

# # Sort index in ascending order:
# whale_returns_df.sort_index(inplace=True)

# # Drop nulls:
# whale_returns_df.dropna(inplace=True)

# # Preview dataframe:
# whale_returns_df.head()

# # Algorithmic Daily Returns:
# # Read Algorithmic returns and set index as "Date"
# algo_returns_csv = Path("CSVs/algo_returns.csv")
# algo_returns_df = pd.read_csv(algo_returns_csv, index_col="Date", parse_dates=True, infer_datetime_format=True)

# # Sort index in ascending order:
# algo_returns_df.sort_index(inplace=True)

# # Drop nulls:
# algo_returns_df.dropna(inplace=True)

# # Preview DataFrame:
# algo_returns_df.head()

##############################################################################
# Read S&P500 returns and set index as "Date"
##############################################################################

# sp500_history_csv = Path("CSVs/sp500_history.csv")
# sp500_history_df = pd.read_csv(sp500_history_csv, index_col="Date", parse_dates=True, infer_datetime_format=True)
sp500_history_df = yf.download('^GSPC', start=start, end=end).Close
# Sort index in ascending order:
sp500_history_df.sort_index(inplace=True)

# Preview DataFrame:
sp500_history_df.head()
# Returns have "$" in front of number.  Check data type of column:
sp500_history_df.dtypes
# Remove "$" from values in "Close" column and convert data type from "object" to "float":
# sp500_history_df["Close"] = sp500_history_df["Close"].str.replace("$", "").astype("float")

# Confirm data type conversion:
sp500_history_df.dtypes
# Calculate S&P 500 daily returns using .pct_change() function:
sp500_daily_returns = sp500_history_df.pct_change()

# Rename column:
sp500_daily_returns.columns = ["S&P 500 Daily"]

# Drop nulls:
sp500_daily_returns.dropna(inplace=True)

# Preview DataFrame
sp500_daily_returns.head()
# Concatenate all dataframes into a single dataframe:
daily_returns_df = pd.concat([dfPortRets,sp500_daily_returns], axis= 'columns', join= 'inner')
daily_returns_df.head()

# Portfolio Analysis
# Performance
# Daily returns, cumulative returns:
# Plot Daily Returns:
daily_returns_df.plot(figsize=(15,10), title="Daily Returns")
plt.margins(x=0)

# Based on the above graph, on a day-to-day basis, the S&P 500 at-large is less
 # volatile than any of the individual portfolios, which makes sense. 
 # Tiger Global Management is the most volatile portfolio, with swings much larger than any other;
 # it may significantly outperform the S&P 500 at times, but at other times,
 # it significantly underperforms the S&P 500. Berkshire Hathaway also appears to display some volatility, at times outperforming the S&P 500, but not to the extent of Tiger Global.
# Plot Cumulative Returns:
cumulative_returns = (1 + daily_returns_df).cumprod()
cumulative_returns.plot(figsize = (15,10), title="Cumulative Returns")
plt.margins(x=0)

# Based on the above graph, during this 4-year stretch from 2015-2019, Algorithm 1 performed the best and led to the most cumulative returns: it started to separate itself in early 2019. This is followed by Berkshire Hathaway, and in third, the S&P 500. Paulson & Co. Inc. had the worst cumulative returns over the 4-year period; in fact, Paulson and Tiger Global Management were the only portfolios to finish in the red.
# Risk
# Box plot to visually show risk:
daily_returns_df.plot(kind = "box", figsize = (15,10), title="Portfolio Risk")

# The largest spread in the above box plot is for the portfolio of Berkshire Hathaway Inc. The smallest spread in the above box plot is for the portfolio of Paulson & Co. Inc. It should be noted that although Tiger Global Management does not have the largest spread, it does have the greatest outliers.
# Calculate the standard deviation for each portfolio:
daily_std_df = pd.DataFrame(daily_returns_df.std()).rename(columns = {0:"Standard Deviation"})
daily_std_df
# Determine which portfolios are riskier than the S&P 500:
higher_std = daily_std_df[daily_std_df["Standard Deviation"] > daily_std_df.loc["S&P500", "Standard Deviation"]]
higher_std
# Tiger Global Management LLC and Berkshire Hathaway Inc. have higher standard deviations than, and are therefore riskier than, the S&P 500.
# Calculate the annualized standard deviation (252 trading days):
annualized_std_df = daily_std_df * np.sqrt(252)

# Rename "Standard Deviation" column to "Annualized Standard_Deviation"
annualized_std_df.columns = ["Annualized Standard Deviation"]

# Make new dataframe with sorted data: 
annualized_std_df_sorted = annualized_std_df.sort_values("Annualized Standard Deviation", ascending=False)
annualized_std_df_sorted
# Again, we see here that both Tiger Global Management and Berkshire Hathaway have higher annualized standard deviations than S&P 500 returns.
# Calculate and plot the rolling standard deviations for all portfolios using a 21-day trading window:
sp500_rolling_std = daily_returns_df.rolling(window=21).std()
sp500_rolling_std.plot(figsize = (15,10), title="21-Day Rolling Standard Deviations")
plt.margins(x=0)

# What we see in the above graph is that in general, all portfolios tend to see an increase in risk at the same time risk increases in the S&P 500. However, the magnitude of these increases vary greatly; for instance, Berkshire Hathaway and Tiger Global Management have a few large spikes in rolling standard deviations, indicating increased risk, while the S&P 500 only sees slight increases in risk during the same timeframe.
# Construct a correlation table:
correlation = daily_returns_df.corr()
# Based on the above correlation table, Algo 2 most closely resembles the returns of the S&P 500 at an 85.9% correlation, followed closely by Soros Fund Management at 83.8%. Algo 1 least resembles the returns of the S&P 500, only correlating at 27.9%.
# Calculate Rolling Beta (rolling covariance / rolling variance) for a single portfolio compared to the total market:

# First, calculate rolling covariance:
rolling_covariance = daily_returns_df['GOOG'].rolling(window=60).cov(daily_returns_df['S&P500'])

# Now, calculate rolling variance:
rolling_variance = daily_returns_df['S&P500'].rolling(window=60).var()

# Finally, calculate and plot rolling beta:
rolling_beta = rolling_covariance / rolling_variance
rolling_beta.plot(figsize=(20, 10), title='Rolling 60-Day Beta of Google')
plt.margins(x=0)

# The above Rolling Beta plot of the Soros Fund tells us about the volatility of the portfolio. A beta of 1 indicates that the security's price tends to move with the market; a beta greater than 1 indicates that the security's price tends to be more volatile than the market; a beta of less than 1 means it tends to be less volatile than the market. We see that in general, the Soros Fund tends to be less volatile than the overall market, staying at a rolling beta of less than 1 for the vast majority of the 4-year period (rolling beta goes above 1 for a short time in early 2017). This indicates that the portfolio is not in fact sensitive to movements in the S&P 500. This is in line with the calculations we saw above, in which the Soros Fund was on the low-end of standard deviation scores.
# Calculate and plot a rolling window using the exponentially weighted moving average:
rolling_ewm = daily_returns_df.ewm(span = 21, adjust = False).mean()
(1 + rolling_ewm).cumprod().plot(figsize = (15,10), title="21-Day Exponentially Weighted Moving Averages")
plt.margins(x=0)

# When plotting the exponentially-weighted moving average with a 21 day half-life, we see that Algo 1 tends to react more significantly to recent price changes than does any other portfolio.
# Sharpe Ratios
# Taking return-to-risk into account:
# Calculate annualized Sharpe Ratios:
annualized_sharpe_ratios = daily_returns_df.mean()*252 / (daily_returns_df.std()*np.sqrt(252))

# Sort Sharpe Ratios:
annualized_sharpe_ratios_sorted = annualized_sharpe_ratios.sort_values(ascending=False)
annualized_sharpe_ratios_sorted
# Visualize the sharpe ratios as a bar plot:
annualized_sharpe_ratios.plot(kind = "bar", title = "Annualized Sharpe Ratios")

# On the basis of Sharpe Ratios, Algo 1 outperformed both the market as a whole as well as the Investment Mangement Firm portfolios. Algo 2, however, underperformed the market as a whole, as well as Berkshire Hathaway. Both Algo 1 and Algo 2 outperformed Soros Fund Managment, Paulson & Co. and Tiger Global Management.
# Build Custom Portfolio of Stocks, Evaluate, and Compare:
# Closing Prices obtained from Google Finance function within Google Sheets and comprised of 1-year's worth of data (5/2018 to 5/2019)
# I chose 3 stocks to analyze: Apple (AAPL), Google/Alphabet (GOOG) and Costco (COST).
# Read the first stock:
# apple_returns_csv = Path("CSVs/aapl_historical.csv")
# apple_df = pd.read_csv(apple_returns_csv, index_col="Trade DATE", parse_dates=True, infer_datetime_format=True)

# # Drop "Symbol" column:
# apple_df = apple_df.drop('Symbol', axis=1)

# # Rename column to identify "AAPL Close":
# apple_df.columns = ["AAPL Close"]

# # Read the second stock:
# google_returns_csv = Path("CSVs/goog_historical.csv")
# google_df = pd.read_csv(google_returns_csv, index_col="Trade DATE", parse_dates=True, infer_datetime_format=True)

# # Drop "Symbol" column:
# google_df = google_df.drop('Symbol', axis=1)

# # Rename column to identify "GOOG Close":
# google_df.columns = ["GOOG Close"]

# # Read the third stock:
# costco_returns_csv = Path("CSVs/cost_historical.csv")
# costco_df = pd.read_csv(costco_returns_csv, index_col="Trade DATE", parse_dates=True, infer_datetime_format=True)

# # Drop "Symbol" column:
# costco_df = costco_df.drop('Symbol', axis=1)

# # Rename column to identify "COST Close":
# costco_df.columns = ["COST Close"]

##############################################################################
# Choose stocks to analyze 
##############################################################################  

# Concatenate all stocks into a single dataframe:
my_stocks_df = pd.concat(dfPrices, axis=1)

# Calculate Portfolio Returns
my_stocks_df = my_stocks_df.pct_change()

# Sort new dataframe:
my_stocks_df.sort_index(ascending=True, inplace=True)

# Drop Nulls
my_stocks_df.dropna(inplace=True)

my_stocks_df.head()
# Calculate weighted returns for the portfolio, assuming an equal number of shares for each stock:
weights = [1/3, 1/3, 1/3, 1/3, 1/3]
my_portfolio_returns = my_stocks_df.pct_change().dot(weights)
my_portfolio_returns.dropna(inplace=True)
my_portfolio_returns.head()

# Add Custom Portfolio to the larger dataframe of fund returns:
total_portfolio_returns_df = pd.concat([my_portfolio_returns, sp500_daily_returns], axis='columns', join='inner')

total_portfolio_returns_df.rename(columns = {0:"AAPL/GOOG/COST"}, inplace = True)

# Drop nulls:
total_portfolio_returns_df.dropna(inplace=True)
total_portfolio_returns_df.head()
# Re-run Portfolio Analysis with my custom portfolio to see how it compares to the others
# Risk:
total_portfolio_std = pd.DataFrame(total_portfolio_returns_df.std()).rename(columns = {0:"Standard Deviation"})
total_portfolio_std = total_portfolio_std.sort_values(by='Standard Deviation', ascending=False)
total_portfolio_std
# As we saw the first time we ran the Standard Deviation table, Tiger Global Management LLC and Berkshire Hathaway Inc. have higher standard deviations than, and are therefore riskier than, the S&P 500. This table also includes my custom portfolio, however, and we see here that my custom portfolio of AAPL/GOOG/COST likewise has a higher standard deviation than, and is therefore riskier than, the S&P 500. This makes sense, as a portfolio of 3 stocks compared to a portfolio of 500 has much less diversification and therefore is much riskier.
# Plot Rolling 60-day standard deviation for custom portfolio:
my_portfolio_rolling = total_portfolio_returns_df[["AAPL/GOOG/COST"]].rolling(window = 60).std()
ax = my_portfolio_rolling.plot(figsize = (20,10), title = 'Rolling 60-Day Standard Deviation for AAPL/GOOG/COST')
ax.legend(["rolling 60"]);
plt.margins(x=0)

# Plot Rolling 21-day standard deviations for all portfolios:
portfolio_rolling_std = total_portfolio_returns_df.rolling(window=21).std()
portfolio_rolling_std.plot(figsize = (20,10), title="21-Day Rolling Standard Deviations")
plt.margins(x=0)

# As we saw the first time we ran the 21-Day Rolling Standard Deviation plot, all portfolios tend to see an increase in risk at the same time risk increases in the S&P 500. However, the magnitude of these increases vary greatly; for instance, Tiger Global Management has a few large spikes in rolling standard deviation, indicating increased risk, while the S&P 500 only sees slight increases in risk during the same timeframe. My custom portfolio of AAPL/GOOG/COST appears to be on the high end of the scale, certainly always above the rolling standard deviation of the S&P 500.
# Annualized Sharpe Ratios for custom portfolio:
my_portfolio_annualized_sharpe_ratios = total_portfolio_returns_df.mean() * 252 / (total_portfolio_returns_df.std() * np.sqrt(252))

# Sort Sharpe Ratios:
my_portfolio_annualized_sharpe_ratios_sorted = my_portfolio_annualized_sharpe_ratios.sort_values(ascending=False)

# Drop nulls:
my_portfolio_annualized_sharpe_ratios_sorted.dropna(inplace=True)
my_portfolio_annualized_sharpe_ratios_sorted
# Visualize the sharpe ratios as a bar plot:
my_portfolio_annualized_sharpe_ratios_sorted.plot(kind = "bar", title = "Annualized Sharpe Ratios")

# On the basis of Sharpe Ratios, Algo 1 outperformed both the market as a whole as well as the Investment Mangement Firm portfolios. My custom portfolio of AAPL/GOOG/COST came in 2nd, just in front of the S&P 500.
# Construct a correlation table:
correlation = total_portfolio_returns_df.corr()
# Based on the above correlation table, the returns of AAPL/GOOG/COST most closely resemble the returns of the S&P 500 at 87.2% correlation; they least closely resemble the returns of Algo 1 at only 26.1%.
# Rolling Beta:
rolling_covariance = total_portfolio_returns_df['AAPL/GOOG/COST'].rolling(window=60).cov(total_portfolio_returns_df['S&P 500 Daily Returns'])
rolling_variance = total_portfolio_returns_df['AAPL/GOOG/COST'].rolling(window=60).var()
rolling_beta = rolling_covariance / rolling_variance
rolling_beta.plot(figsize=(20, 10), title='Rolling 60-Day Beta of AAPL/GOOG/COST')
plt.margins(x=0)

# The above Rolling Beta plot of my custom portfolio of AAPL/GOOG/COST tells us about the volatility of the portfolio. A beta of 1 indicates that the security's price tends to move with the market; a beta greater than 1 indicates that the security's price tends to be more volatile than the market; a beta of less than 1 means it tends to be less volatile than the market. We see that for the entir 1-year timeframe, the portfolio is less volatile than the overall market, staying at a rolling beta of less than 1. This indicates that the portfolio is not in fact sensitive to movements in the S&P 500.