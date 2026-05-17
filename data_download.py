import yfinance as yf

# Download NIFTY 50 data
nifty = yf.download("^NSEI", start="2015-01-01")

# Save to CSV
nifty.to_csv("Data/Raw Data/nifty.csv")
vix = yf.download("^INDIAVIX", start="2015-01-01")
vix.to_csv("Data/Raw Data/vix.csv")
print("Data downloaded successfully!")
print(nifty.head())