import pandas as pd
import numpy as np
import yfinance as yf
import datetime
from scipy.optimize import minimize
import datetime
import matplotlib.pyplot as plt

tickers=['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']
end_date=datetime.datetime.today()
start_date=end_date - datetime.timedelta(days=365*10)
trading_days=252

print('setup complete')
print('tickers:',tickers)
print('start:',start_date.date(), '|| end:',end_date.date())

def get_data(ticker,start_date,end_date):


#Downloads price data for given tickers and computes daily returns

    data=yf.download(ticker,start=start_date,end=end_date)['Close']
    returns=data.pct_change().dropna()
    return data,returns

def portfolio_statistics():
    mean_daily_returns=returns.mean()
    mean_annual_returns=mean_daily_returns*trading_days
    cov_matrix()=returns.cov()
    print('Portfolio statistics calculated')
    return mean_annual_returns,cov_matrix

def