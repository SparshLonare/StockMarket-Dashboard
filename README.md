# 📈 Stock Market Dashboard [InternID(CITS2284)]

An interactive stock market dashboard built with **Python**, **Streamlit**, **yfinance**, and **Plotly**. Search any stock ticker, view live and historical price data, compare multiple stocks, and explore key company information — all in a clean web interface.

## Features

- 🔍 Look up any stock by ticker symbol (e.g. `AAPL`, `TSLA`, `MSFT`)
- 📅 Choose a custom date range for historical data
- 🕯️ Candlestick or line chart view
- 📊 20-day and 50-day moving averages
- 📦 Volume chart
- ⚖️ Compare multiple tickers on a normalized % change chart
- 🏢 Company info (sector, industry, market cap, business summary)
- 🗂️ Raw data table view

## Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io/) | Web app framework / UI |
| [yfinance](https://pypi.org/project/yfinance/) | Fetches stock data from Yahoo Finance |
| [pandas](https://pandas.pydata.org/) | Data handling and calculations |
| [Plotly](https://plotly.com/python/) | Interactive charts |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/stock-market-dashboard.git
cd stock-market-dashboard
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The dashboard will open automatically at `http://localhost:8501`.

## Project Structure

```
stock-market-dashboard/
├── app.py              # Main Streamlit app
├── requirements.txt    # Python dependencies
└── README.md
```

## Usage

1. Enter a stock ticker in the sidebar (e.g. `AAPL`).
2. Set a start and end date for the historical data range.
3. Choose between a candlestick or line chart, and toggle moving averages.
4. (Optional) Enter comma-separated tickers to compare performance against the main stock.
5. Expand the **"View raw data"** and **"Company info"** sections for more detail.

## Notes

- Data is sourced live from Yahoo Finance via `yfinance` and is **not real-time** — there may be a short delay.
- Data is cached for 5 minutes to reduce repeated API calls.
- This project is for educational purposes and **should not be used for actual investment decisions**.

## Future Improvements

- [ ] Add technical indicators (RSI, MACD, Bollinger Bands)
- [ ] Portfolio tracker with profit/loss calculation
- [ ] News headlines integration
- [ ] Deploy to Streamlit Community Cloud

## License

This project is open source and available under the [MIT License](LICENSE).