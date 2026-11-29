"""
Quant profile of Vusion (Euronext Paris: VU.PA) vs the CAC 40 Total Gross Product index.

Setup (once, in a terminal):   pip install yfinance numpy
Run:                           python vusion_quant.py
"""
import numpy as np
import yfinance as yf

TICKER = "VU.PA"
INDEX = "PX1GR"       
YEARS = 3
DAYS_PER_YEAR = 252


def get_prices(ticker, years):
    data = yf.download(ticker, period=f"{years}y", auto_adjust=True, progress=False)
    return data["Close"].to_numpy().flatten()   # pandas -> plain numpy array


def max_drawdown(prices):
    running_peak = np.maximum.accumulate(prices)   # highest price so far, day by day
    drawdowns = prices / running_peak - 1          # % below that peak
    return drawdowns.min()


def analyse(stock, index):
    # Daily returns: today's price / yesterday's price - 1
    r = stock[1:] / stock[:-1] - 1
    m = index[1:] / index[:-1] - 1

    # Volatility: daily std, scaled to a year by sqrt(252)
    vol_daily = np.std(r, ddof=1)
    vol_annual = vol_daily * np.sqrt(DAYS_PER_YEAR)

    # Return: compounded, then per year (geometric mean)
    total = np.prod(1 + r) - 1
    years = len(r) / DAYS_PER_YEAR
    annual_return = (1 + total) ** (1 / years) - 1

    # Beta: how much the stock moves per 1% move in the market
    beta = np.cov(r, m)[0, 1] / np.var(m, ddof=1)
    corr = np.corrcoef(r, m)[0, 1]

    # Tails: skew (lopsidedness) and excess kurtosis (fat tails; normal = 0)
    z = (r - r.mean()) / r.std()
    skew = np.mean(z**3)
    kurt = np.mean(z**4) - 3

    # Recent vs long-run risk: volatility over the last 30 trading days
    vol_30d = np.std(r[-30:], ddof=1) * np.sqrt(DAYS_PER_YEAR)

    return {
        "Total return": f"{total:.1%}",
        "Annual return (compounded)": f"{annual_return:.1%}",
        "Annual volatility": f"{vol_annual:.1%}",
        "Volatility, last 30 days": f"{vol_30d:.1%}",
        "Return / volatility": f"{annual_return / vol_annual:.2f}",
        "Max drawdown": f"{max_drawdown(stock):.1%}",
        "Beta vs CAC 40": f"{beta:.2f}",
        "Correlation vs CAC 40": f"{corr:.2f}",
        "Worst day": f"{r.min():.1%}",
        "Best day": f"{r.max():.1%}",
        "Skew": f"{skew:.2f}",
        "Excess kurtosis": f"{kurt:.2f}",
    }


if __name__ == "__main__":
    stock = get_prices(TICKER, YEARS)
    index = get_prices(INDEX, YEARS)
    n = min(len(stock), len(index))      # keep both series the same length
    results = analyse(stock[-n:], index[-n:])

    print(f"\n{TICKER} — last {YEARS} years ({n} trading days)\n")
    for name, value in results.items():
        print(f"{name:<28}{value:>10}")
