import pandas as pd
import numpy as np
from hmmlearn.hmm import GaussianHMM
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Load processed data
df = pd.read_csv("Data/Processed Data/nifty_features.csv")

# Remove missing values
df = df.dropna()

# Select features
features = df[["returns", "volatility"]]

# Remove infinite values
features = features.replace([np.inf, -np.inf], np.nan)
features = features.dropna()

# Standardize features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# Train HMM
model = GaussianHMM(
    n_components=3,
    covariance_type="diag",
    n_iter=1000,
    random_state=42
)

model.fit(scaled_features)

# Predict regimes
df = df.iloc[-len(scaled_features):]
df["Regime"] = model.predict(scaled_features)

# Plot regimes
plt.figure(figsize=(15,6))

for regime in range(3):
    regime_data = df[df["Regime"] == regime]

    plt.scatter(
        pd.to_datetime(regime_data["Date"]),
        regime_data["Close"],
        label=f"Regime {regime}",
        s=10
    )

plt.title("HMM Market Regime Detection")
plt.xlabel("Time")
plt.ylabel("NIFTY Close Price")
plt.legend()

plt.show()

# Analyze regime characteristics
regime_summary = df.groupby("Regime")[["returns", "volatility"]].mean()

print("\nRegime Summary:")
print(regime_summary)

# Human-readable labels
regime_labels = {
    0: "Weak/Bearish",
    1: "Stable Bull",
    2: "High Volatility"
}

df["Regime Label"] = df["Regime"].map(regime_labels)

print(df[["Date", "Regime", "Regime Label"]].head())

# Portfolio allocation logic
def allocation(regime):

    if regime == 1:  # Stable Bull
        return 1.0

    elif regime == 2:  # High Volatility
        return 0.5

    else:  # Weak/Bearish
        return 0.2

# Apply allocation
df["Allocation"] = df["Regime"].apply(allocation)

print(df[["Date", "Regime Label", "Allocation"]].head())

# Save regime detection output
df.to_csv("Data/Processed Data/regime_output.csv", index=False)

print("Regime output saved successfully!")