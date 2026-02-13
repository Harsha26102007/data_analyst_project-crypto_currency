import yfinance as yf
import pandas as pd

COINS = [
    "BTC-USD",
    "ETH-USD",
    "ADA-USD",
    "SOL-USD",
    "DOT-USD",
    "AVAX-USD",
    "DOGE-USD",
    "BNB-USD",
    "XRP-USD",
    "MATIC-USD"
]

START_DATE = "2021-01-01"
END_DATE = "2026-01-01"

all_data = []

for coin in COINS:
    df = yf.download(coin, start=START_DATE, end=END_DATE, progress=False)

    if df.empty:
        print(f"❌ No data for {coin}")
        continue

    df = df.reset_index()

    clean_df = pd.DataFrame({
        "Date": df["Date"],
        "Close": df["Close"].squeeze(),
        "Coin": coin
    })

    all_data.append(clean_df)
    print(f"Loaded {coin}: {clean_df.shape[0]} rows")

final_df = pd.concat(all_data, ignore_index=True)

final_df.to_csv("crypto_close_clean.csv", index=False)

print("\nCoins in crypto_close_clean.csv:")
print(final_df["Coin"].unique())
