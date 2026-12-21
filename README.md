# Financial Analysis Portfolio

Data-driven investment research projects in Python.

| Project | Question | Skills |
|---|---|---|
| [Does the 60/40 still work?](notebooks/60_40_risk_return_study.ipynb) | Is the classic 60% stock / 40% bond portfolio still a good hedge after 2022? | Backtesting, risk metrics (Sharpe, Sortino, drawdown), correlation analysis, stress testing |

---

## Does the 60/40 Portfolio Still Work?

A risk/return study comparing three portfolios from **2004 to 2026** using daily ETF data, monthly rebalancing and actual T-bill rates as the risk-free rate:

| Portfolio | Holdings |
|---|---|
| **60/40** | 60% SPY (S&P 500), 40% AGG (US bonds) |
| **QQQ** | 100% Nasdaq-100 |
| **Roth-style mix** | 70% VTI (total US market), 20% EFA (international), 10% AGG |

Each is stress-tested on the **2008 financial crisis**, the **2020 COVID crash** and the **2022 rate shock**.

### Headline results (2004–2026)

| | CAGR | Volatility | Sharpe | Max drawdown | \$10k became |
|---|---|---|---|---|---|
| 60/40 | 7.7% | 11.2% | 0.56 | −35.8% | \$55k |
| QQQ | 14.5% | 21.6% | 0.65 | −53.4% | \$221k |
| Roth-style mix | 9.1% | 16.9% | 0.50 | −52.2% | \$74k |

### Crisis returns (S&P 500 peak to trough)

| | 2008 GFC | 2020 COVID | 2022 rate shock |
|---|---|---|---|
| 60/40 | −35.8% | −21.6% | −20.4% |
| QQQ | −51.6% | −27.9% | −34.3% |
| Roth-style mix | −52.2% | −31.5% | −24.8% |
| *Bonds (AGG) alone* | *+7.4%* | *−1.3%* | *−14.4%* |

![Rolling stock/bond correlation](figures/rolling_stock_bond_correlation.png)

![Growth and drawdown](figures/growth_and_drawdown.png)

### Findings

**Short answer: the 60/40 still reduces risk, but the *reason* it works has changed.** It used to protect you because bonds rose when stocks fell. Since 2022 it protects you mostly because it simply owns less stock.

**1. Over the full 23 years, the 60/40 traded return for a smoother ride.**
\$10,000 grew to about **\$55,000** in the 60/40, **\$74,000** in the Roth-style mix and **\$221,000** in QQQ. The 60/40 had the lowest volatility (11.2% vs. 16.9% and 21.6%) and by far the smallest worst-case loss (−35.8% vs. roughly −52% to −53%). Its Sharpe ratio (0.56) landed between the Roth-style mix (0.50) and QQQ (0.65).

**2. In 2008 the hedge worked exactly as designed.**
While SPY fell 55%, bonds (AGG) *gained* 7%. The 60/40 lost 36%, about 16 percentage points less than the two stock-heavy portfolios.

**3. In 2020 bonds were roughly flat (−1%)** but still cushioned the drop: −21.6% for the 60/40 vs. −27.9% (QQQ) and −31.5% (Roth-style).

**4. In 2022 the hedge failed.**
Stocks *and* bonds fell together: SPY −24.5%, AGG −14.4%, a positive correlation of +0.27 during the window. The 60/40 still lost the least (−20%), but about 6 of those 20 points came from the bonds that were supposed to protect it. It was also the slowest of the three to recover (517 trading days vs. 488 for QQQ and 497 for the Roth-style mix). In 2008 and 2020 it had recovered faster than the Roth-style mix, though not faster than QQQ.

**5. This looks like a regime change, not a one-off.**
The average rolling stock/bond correlation was **−0.19 from 2008–2021** and **+0.20 from 2022 on**. The 60/40's Sharpe ratio fell from **0.65 (2004–2021) to 0.25 (2022–2026)**. When inflation and interest rates are the main risk, rising rates hurt stocks and bonds at the same time.

**6. Other observations.**
- **QQQ** had the best return and best Sharpe, but with the deepest crashes. It also carries hindsight bias (see Limitations).
- The **Roth-style mix** returned more than the 60/40, but with a lower Sharpe. Its 20% in international stocks (EFA) lagged the US over this period. For a young investor with decades to go, a higher-return, higher-volatility mix in a tax-free account can still be a reasonable choice. The point of the metrics is to make that trade-off visible.

**Bottom line:** the 60/40 is not dead, but investors shouldn't assume bonds will offset stock losses the way they did in 2008. Natural extensions of this study: test long-term Treasuries, TIPS (inflation-protected bonds), cash, or trend-following as alternative diversifiers.

Full methodology, charts and limitations: **[the notebook](notebooks/60_40_risk_return_study.ipynb)**.

---

## How to run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py      # optional: refresh data/prices.csv
jupyter notebook notebooks/60_40_risk_return_study.ipynb
```

## Repository layout

```
data/prices.csv          Daily adjusted prices (Yahoo Finance), saved for reproducibility
scripts/download_data.py Downloads the price data
notebooks/               Analysis notebooks
figures/                 Charts exported by the notebooks
```

*For educational purposes only; not investment advice.*
