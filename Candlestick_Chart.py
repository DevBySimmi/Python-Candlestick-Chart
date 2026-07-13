import pandas as pd
import numpy as np
import mplfinance as mpf

# Random data generate
np.random.seed(10)

dates = pd.date_range("2025-01-01", periods=50)

price = 100

data = []

for i in range(50):
    open_price = price
    close_price = open_price + np.random.uniform(-5, 5)
    high = max(open_price, close_price) + np.random.uniform(0, 3)
    low = min(open_price, close_price) - np.random.uniform(0, 3)
    volume = np.random.randint(100000, 500000)

    data.append([open_price, high, low, close_price, volume])
    price = close_price

df = pd.DataFrame(
    data,
    columns=["Open", "High", "Low", "Close", "Volume"],
    index=dates
)

mpf.plot(
    df,
    type="candle",
    style="charles",
    title="Sample Candlestick Chart",
    volume=True,
    figsize=(12, 8)
)