import pandas as pd
import matplotlib.pyplot as plt

# Load regime output
df = pd.read_csv("Data/Processed Data/regime_output.csv")

# Allocation logic
def allocation(regime):

    if regime == 1:
        return 1.0

    elif regime == 2:
        return 0.5

    else:
        return 0.2

# Apply allocation
df["Allocation"] = df["Regime"].apply(allocation)

# Strategy returns
df["Strategy_Returns"] = df["returns"] * df["Allocation"]

# Market cumulative returns
df["Cumulative_Market"] = (1 + df["returns"]).cumprod()

# Strategy cumulative returns
df["Cumulative_Strategy"] = (1 + df["Strategy_Returns"]).cumprod()

# Convert dates
df["Date"] = pd.to_datetime(df["Date"])

# Plot comparison
plt.figure(figsize=(15,6))

plt.plot(
    df["Date"],
    df["Cumulative_Market"],
    label="Market Buy & Hold"
)

plt.plot(
    df["Date"],
    df["Cumulative_Strategy"],
    label="Adaptive Regime Strategy"
)

plt.title("Adaptive Strategy vs Market")
plt.xlabel("Date")
plt.ylabel("Portfolio Growth")

plt.legend()

plt.show()