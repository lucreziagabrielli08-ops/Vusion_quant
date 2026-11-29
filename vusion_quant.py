"""
Quant profile of Vusion (Euronext Paris: VU.PA) vs the CAC 40 Gross Total Return index.

Setup (once, in a terminal):   pip install -r requirements.txt
Run:                           python vusion_quant.py
"""
import numpy as np
import pandas as pd
import yfinance as yf

TICKER = "VU.PA"
INDEX = "PX1GR"       # CAC 40 Gross Total Return (dividends reinvested). Fallback: "^FCHI" (price-only CAC 40)
YEARS = 3
DAYS_PER_YEAR = 252
RF_ANNUAL = 0.0284    # risk-free rate: German 3-month Bubill, secondary-market yield, 27 Nov 2026


def get_prices(ticker, years):
    """Dividend-adjusted daily closing prices, as a pandas Series indexed by date."""
    data = yf.download(ticker, period=f"{years}y", auto_adjust=True, progress=False)
    if data.empty:
        raise ValueError(f"No data returned for '{ticker}'. Check the ticker on Yahoo Finance.")
    close = data["Close"]
    if isinstance(close, pd.DataFrame):      # newer yfinance returns one column per ticker
        close = close.iloc[:, 0]
    return close.dropna()


def align(stock, index):
    """Keep only the dates where BOTH series have a price, so each day's stock return
    is compared with the index return from the same day."""
    both = pd.concat([stock, index], axis=1, join="inner").dropna()
    return both.iloc[:, 0].to_numpy(), both.iloc[:, 1].to_numpy()


def max_drawdown(prices):
    running_peak = np.maximum.accumulate(prices)   # highest price so far, day by day
    drawdowns = prices / running_peak - 1          # % below that peak
    return drawdowns.min()                         # min = most negative value = max drawdown


def analyse(stock, index):
    # Daily returns: today's price / yesterday's price - 1
    r = stock[1:] / stock[:-1] - 1
    m = index[1:] / index[:-1] - 1

    # Volatility: daily std, scaled to a year by sqrt(252)
    vol_daily = np.std(r, ddof=1)   # the mean is calculated on the sample, average divudung by 1/(n-1) to correct the std
    vol_annual = vol_daily * np.sqrt(DAYS_PER_YEAR)

    # Return: compounded, then per year (geometric mean)
    total = np.prod(1 + r) - 1
    years = len(r) / DAYS_PER_YEAR
    annual_return = (1 + total) ** (1 / years) - 1

    # Sharpe ratio: average daily return ABOVE the risk-free rate, per unit of risk, annualised.
    # Uses the arithmetic mean of excess returns (the standard definition).
    rf_daily = (1 + RF_ANNUAL) ** (1 / DAYS_PER_YEAR) - 1
    excess = r - rf_daily
    sharpe = excess.mean() / np.std(excess, ddof=1) * np.sqrt(DAYS_PER_YEAR)

    # Beta: how much the stock moves per 1% move in the market
    beta = np.cov(r, m)[0, 1] / np.var(m, ddof=1)
    corr = np.corrcoef(r, m)[0, 1]

    # Tails: skew (lopsidedness) and excess kurtosis (fat tails; normal = 0)
    # ddof=0 on purpose: these are the standard moment definitions
    z = (r - r.mean()) / np.std(r, ddof=0)
    skew = np.mean(z**3)
    kurt = np.mean(z**4) - 3

    # Recent vs long-run risk: volatility over the last 30 trading days
    vol_30d = np.std(r[-30:], ddof=1) * np.sqrt(DAYS_PER_YEAR)

    return {
        "Total return": f"{total:.1%}",
        "Annual return (compounded)": f"{annual_return:.1%}",
        "Annual volatility": f"{vol_annual:.1%}",
        "Volatility, last 30 days": f"{vol_30d:.1%}",
        f"Sharpe ratio (rf {RF_ANNUAL:.2%})": f"{sharpe:.2f}",
        "Max drawdown": f"{max_drawdown(stock):.1%}",
        "Beta vs CAC 40": f"{beta:.2f}",
        "Correlation vs CAC 40": f"{corr:.2f}",
        "Worst day": f"{r.min():.1%}",
        "Best day": f"{r.max():.1%}",
        "Skew": f"{skew:.2f}",
        "Excess kurtosis": f"{kurt:.2f}",
    }


if __name__ == "__main__":
    stock, index = align(get_prices(TICKER, YEARS), get_prices(INDEX, YEARS))
    results = analyse(stock, index)

    print(f"\n{TICKER} vs {INDEX} — last {YEARS} years ({len(stock)} common trading days)\n")
    for name, value in results.items():
        print(f"{name:<28}{value:>10}")
