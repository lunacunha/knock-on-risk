"""Check which tickers have price data in yfinance, and since when."""

import yfinance as yf # library name = yf

TICKERS = [
    # My holdings
    "NVDA", "FLUT", "SPY", "VT", 
    # Sector ETFs
    "XLE", "XLF", "XLK", "XLV", "XLI", "XLU",
    "XLY", "XLP", "XLB", "XLRE", "XLC", "JETS",
]

for ticker in TICKERS:
    prices = yf.Ticker(ticker).history(period="max") # to get all the historic data

    if prices.empty:
        print(f"{ticker:10} NO DATA") # if there is no data on this
    else:
        first_date = prices.index[0].date() 
        last_date = prices.index[-1].date()
        print(f"{ticker:10} {first_date} -> {last_date}  ({len(prices)} days)") 

