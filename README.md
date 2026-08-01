# 📈 Financial Market ETL & Volatility Pipeline

An automated Python data engineering pipeline that extracts live stock market data, engineers financial features, and loads the structured data into an SQLite database for downstream analytics.

## 🏗️ Architecture
* **Extract:** Pulls live market data (6-month historical) using the `yfinance` API.
* **Transform:** Cleans data and calculates 20-Day/50-Day Simple Moving Averages (SMA) and Daily Volatility (Returns) using `pandas`.
* **Load:** Exports the transformed dataset into a local `sqlite3` database for production storage.
* **Visualize:** Generates an executive-ready, dark-mode financial chart using `matplotlib`.

## 📊 Output Visualization
![Market Trend Analysis](market_trend_analysis.png)

## 🛠️ Tech Stack
* Python (`pandas`, `matplotlib`, `yfinance`)
* SQLite
* Virtual Environments (`virtualenv`)