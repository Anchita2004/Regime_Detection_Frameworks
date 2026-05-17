## Overview
This project implements a regime-aware quantitative framework using Hidden Markov Models (HMMs) to identify hidden market states from historical financial data and dynamically adjust portfolio exposure.

The system analyzes:

> market returns
> rolling volatility
> volatility index behavior

and classifies market conditions into:

> bullish regimes
> bearish regimes
> high-volatility regimes

Based on the detected regime, the framework adaptively modifies portfolio allocation and evaluates performance against a traditional buy-and-hold strategy.

## Technologies Used
Python
Pandas
NumPy
yfinance
hmmlearn
matplotlib
scikit-learn

## Data Sources
NIFTY 50 (^NSEI)
India VIX (^INDIAVIX)

Historical market data is collected using Yahoo Finance.
