import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Download 1 month of Apple stock data
data = yf.download("AAPL", period="1mo")

print("📈 Apple Stock Data (Last Month):")
print(data.head())

# Plot closing prices
data["Close"].plot(title="Apple Closing Price (1 Month)")
plt.show()