import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

# --- 1. EXTRACT ---
ticker_symbol = "AAPL"
print(f"Fetching data for {ticker_symbol}...")
stock = yf.Ticker(ticker_symbol)
data = stock.history(period="6mo")

# --- 2. TRANSFORM ---
print("Calculating moving averages and volatility...")
data["SMA_20"] = data["Close"].rolling(window=20).mean()
data["SMA_50"] = data["Close"].rolling(window=50).mean()
data["Daily_Return"] = data["Close"].pct_change()
data = data.dropna()

# --- 3. VISUALIZE ---
print("Generating visualization...")
plt.style.use("dark_background")
plt.figure(figsize=(14, 7))

plt.plot(
    data.index, data["Close"], label="Close Price", color="#00e676", linewidth=2
)
plt.plot(
    data.index,
    data["SMA_20"],
    label="20-Day SMA",
    color="#2979ff",
    linestyle="--",
)
plt.plot(
    data.index,
    data["SMA_50"],
    label="50-Day SMA",
    color="#ff3d00",
    linestyle="-.",
)

plt.title(
    f"{ticker_symbol} - 6 Month Trend & Moving Averages",
    fontsize=16,
    fontweight="bold",
)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Price (USD)", fontsize=12)
plt.legend(loc="upper left")
plt.grid(color="gray", linestyle=":", linewidth=0.5, alpha=0.5)

plt.tight_layout()
# Save image file for README documentation
plt.savefig("market_trend_analysis.png", dpi=300)
plt.show()

# --- 4. LOAD: Exporting clean data to SQLite DB ---
print("Loading processed data into SQLite database...")
conn = sqlite3.connect("finance_pipeline.db")

# Convert index (Date) into a proper column before exporting
data_reset = data.reset_index()
data_reset["Date"] = data_reset["Date"].dt.strftime("%Y-%m-%d")

# Load into SQLite
data_reset.to_sql(
    "stock_daily_metrics", conn, if_exists="replace", index=False
)
conn.close()

print("ETL Pipeline Execution Complete! Database created: finance_pipeline.db")
