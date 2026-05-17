import pandas as pd

# Load NIFTY data
df = pd.read_csv("Data/Raw Data/nifty.csv", skiprows=2)

# Rename columns
df.columns = ["Date", "Close", "High", "Low", "Open", "Volume"]

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], dayfirst="True")

# Convert numeric columns
numeric_cols = ["Close", "High", "Low", "Open", "Volume"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Calculate daily returns
df["returns"] = df["Close"].pct_change()

# Calculate rolling volatility (20-day)
df["volatility"] = df["returns"].rolling(20).std()

# Save processed data
df.to_csv("Data/Processed Data/nifty_features.csv", index=False)

print(df.head())
print("\nFeature engineering completed successfully!")