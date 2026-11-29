# Vusion_quant

A quantitative risk profile of **Vusion** (Euronext Paris: `VU.PA`) against the **CAC 40 Gross Total Return** index, over the last 3 years of daily data.

Built in Python with NumPy as a personal project stemmed from a team equity pitch on Vusion (Strand Global Investment Academy stock pitch competition, King's College London, November 2026, 3rd place).

## What it measures

| Metric | What it tells you |
|---|---|
| Total / annual return | How much the stock made, compounded and expressed per year |
| Annual volatility | How much the daily returns swing, scaled to a year (×√252) |
| Volatility, last 30 days | Whether the stock is currently calmer or wilder than usual |
| Sharpe ratio | Return earned **above a risk-free investment**, per unit of risk |
| Max drawdown | The worst fall from a previous peak |
| Beta vs CAC 40 | How much the stock moves for a 1% move in the market |
| Correlation vs CAC 40 | How closely it follows the market (−1 to 1) |
| Worst / best day | The single largest daily moves |
| Skew, excess kurtosis | Whether the returns are lopsided and fat-tailed compared with a normal distribution |

## Results

<!-- Paste the output of `python vusion_quant.py` here, with the date you ran it. -->

| Metric | Vusion |
|---|---|
| Total return | |
| Annual return (compounded) | |
| Annual volatility | |
| Volatility, last 30 days | |
| Sharpe ratio (rf 2.84%) | |
| Max drawdown | |
| Beta vs CAC 40 | |
| Correlation vs CAC 40 | |
| Worst day | |
| Best day | |
| Skew | |
| Excess kurtosis | |

*Data: Yahoo Finance via `yfinance`, run on DD Month 2026.*

## Method

- **Prices:** daily closes adjusted for dividends and splits (`auto_adjust=True`), so returns include dividends.
- **Benchmark:** the CAC 40 *Gross Total Return* index, which also includes reinvested dividends. Comparing like with like avoids flattering the stock against a price-only index.
- **Alignment:** the stock and index are matched **by date**, keeping only days when both traded. Each stock return is then compared with the index return from the same day.
- **Returns:** simple daily returns, `P_t / P_{t-1} − 1`. Annual return is the compounded (geometric) average.
- **Sharpe ratio:** `mean(r − r_f) / std(r − r_f) × √252`, using daily excess returns over a **German 3-month Bubill** yield of 2.84% (secondary-market close, 27 Nov 2026), converted to a daily rate. A short-dated bill is used rather than the 10-year Bund, because the Sharpe ratio needs a short-horizon riskless return, and longer bonds carry interest-rate risk and a term premium.
- **Beta:** `Cov(r_stock, r_index) / Var(r_index)`, using sample (ddof=1) estimates.

## Limitations

- Three years is a short window, and beta estimated from one period can shift a lot in the next.
- The risk-free rate is a single snapshot: the 3-month Bubill yield on 27 Nov 2026 (2.84%), held constant across all three years. Euro short-term rates moved a lot over that period (the ECB deposit rate fell from 4% to 2% between June 2024 and June 2025, then rose to 2.5% by September 2026). Subtracting each day's own Bubill yield (or the daily €STR) would be more accurate. Because rates were higher than 2.84% for much of 2024, the reported Sharpe ratio is likely slightly overstated.
- Annualising volatility with √252 assumes daily returns are independent, which fat tails and volatility clustering break.
- The results are historical and descriptive. They are not a forecast or investment advice.

## How to run

```bash
pip install -r requirements.txt
python vusion_quant.py
```
