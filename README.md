# Vusion_quant

A quantitative risk profile of **Vusion** (Euronext Paris: `VU.PA`) against the **CAC 40** index (`^FCHI`), over the last 3 years of daily data.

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

## Method

- **Prices:** daily closes adjusted for dividends and splits (`auto_adjust=True`), so returns include dividends.
- **Benchmark:** the CAC 40 price index (`^FCHI`). The Gross Total Return version (PX1GR) isn't available on Yahoo Finance. The index enters only the beta and correlation, which depend on day-to-day co-movement and are barely affected by dividends.
- **Alignment:** the stock and index are matched **by date**, keeping only days when both traded. Each stock return is then compared with the index return from the same day.
- **Returns:** simple daily returns, `P_t / P_{t-1} − 1`. Annual return is the compounded (geometric) average.
- **Sharpe ratio:** `mean(r − r_f) / std(r − r_f) × √252`, using daily excess returns over a **German 3-month Bubill** yield of 2.84% (secondary-market close, 27 Nov 2026), converted to a daily rate. A short-dated bill is used rather than the 10-year Bund, because the Sharpe ratio needs a short-horizon riskless return, and longer bonds carry interest-rate risk and a term premium.
- **Beta:** `Cov(r_stock, r_index) / Var(r_index)`, using sample (ddof=1) estimates.

### Results compared over two windows

Over 3- and 5-year windows of daily data up to 27 Nov 2026.

| Metric | 3 years | 5 years |
|---|---|---|
| Total return | 66.4% | 131.9% |
| Annual return (compounded) | 18.2% | 18.0% |
| Annual volatility | 50.3% | 59.9% |
| Volatility, last 30 days | 53.0% | 53% |
| Sharpe ratio (rf 2.84%) | 0.52 | 0.56 |
| Max drawdown | −63.2% | -63.2 |
| Beta vs CAC 40 | 0.82 | 0.84 |
| Correlation vs CAC 40 | 0.23 | 0.23 |
| Worst day | −12.0% | -58.3% |
| Best day | +24.0% | +33.9% |
| Skew | 1.16 | -1.27 |
| Excess kurtosis | 7.9 | 55.52 |

*Data: Yahoo Finance via `yfinance`, daily closes up to 27 November 2026.*

## Key findings

- **High volatility, low beta.** Vusion's volatility is 50–60% a year, yet its beta to the CAC 40 is about 0.8 in both windows. With a correlation of 0.23, the market explains only about 5% of its daily variance (ρ²): almost all of its risk is company-specific.
- **Beta is lower than the pitch assumed.** Our pitch valuation used a beta of 1.2. Every estimate checked here is well below that:

  | Source | Beta |
  |---|---|
  | Yahoo Finance (raw) | 0.67 |
  | Bloomberg (Blume-adjusted: 0.67 × raw + 0.33) | 0.78 |
  | This script, 3 years of daily data | 0.82 |
  | This script, 5 years of daily data | 0.84 |

  Bloomberg's 0.78 is consistent with a raw beta of 0.67 after the Blume adjustment. The 1.2 therefore appears conservative: in WACC a higher beta means a higher cost of equity and a lower valuation.
- **One day can rewrite the tail statistics.** The 5-year window includes 23 June 2023, when the stock fell 58.3% after a short-seller report. That single day lifts excess kurtosis from 7.9 to 55.5 and flips skew from +1.16 to −1.27, while beta barely moves (0.82 → 0.84). The fat tails are clear in both windows, but the sign and size of skew and kurtosis depend on a handful of extreme days.
- **Severe drawdowns recur.** The stock compounded about 18% a year in both windows, but fell 63% from an all-time high in June 2025 to €99.95 on 30 March 2026, a fall that coincided with heavy short-seller positioning, analyst target cuts, and concerns over US rollout timing and tariffs. It had also fallen about 60% in 2023. Two falls of this size in three years suggest they are a feature of the stock, not a one-off.
- **The Sharpe ratio is not statistically significant.** 0.52 over 3 years and 0.56 over 5, but with standard errors of about 0.61 and 0.48, neither window can separate a genuine risk premium from luck.

## Limitations

- Three and five years are a short windows, and statistics that depend on extreme days (skew, kurtosis, max drawdown) change sharply with the period chosen.
- The risk-free rate is a single snapshot: the 3-month Bubill yield on 27 Nov 2026 (2.84%), held constant across all three years. Euro short-term rates moved a lot over that period (the ECB deposit rate fell from 4% to 2% between June 2024 and June 2025, then rose to 2.5% by September 2026). Subtracting each day's own Bubill yield (or the daily €STR) would be more accurate. Because rates were higher than 2.84% for much of 2024, the reported Sharpe ratio is likely slightly overstated.
- The benchmark excludes dividends while Vusion's prices include them. This doesn't matter for beta and correlation, but any future comparison of *returns* against the index (e.g. alpha) would need a total return benchmark.
- Annualising volatility with √252 assumes daily returns are independent, which fat tails and volatility clustering break.
- The results are historical and descriptive. They are not a forecast or investment advice.

## Open questions
- **Do extreme company-specific moves revert or drift?** Vusion fell 58.3% on 23 June 2023 after a short-seller report, then rebounded about 34% within two weeks. Earlier research on US stocks (Chan, 2003) found that moves without news tend to reverse while moves with news tend to drift. Does that split hold for European small- and mid-caps in 2015–2026, and do short-seller attacks behave like overreactions?
- **Do disclosed short positions predict returns and crash risk?** Both of Vusion's major drawdowns coincided with heavy short-selling. EU rules require large net short positions to be published, which allows a test using only information that was public at the time.

## How to run

```bash
pip install -r requirements.txt
python vusion_quant.py
```
