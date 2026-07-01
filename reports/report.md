# Bitcoin Sentiment and Hyperliquid Trader Performance

## Executive Summary

This analysis examines 211,218 Hyperliquid trade records across 32 accounts and matches each trade to the daily Bitcoin Fear & Greed Index classification.

The strongest result was that Extreme Greed had the highest typical realised-PnL efficiency: approximately $7,500 median daily realised PnL per $1M traded. Statistical testing found Extreme Greed was significantly higher than Greed and Neutral after Holm correction.

However, positive PnL was concentrated among a small group of traders, so conclusions apply to this dataset sample rather than all market participants.

---

## Data and Method

- Hyperliquid historical trader dataset: 211,224 trade rows
- Bitcoin Fear & Greed Index: daily sentiment labels
- Trade records were joined to sentiment data using the calendar date extracted from `Timestamp IST`.
- Realised-PnL metrics use rows where `closed_pnl != 0`.
- Daily PnL efficiency is calculated as:

`daily realised PnL / daily traded volume × $1,000,000`

This is an efficiency proxy, not ROI, because account capital and reliable leverage data are unavailable.

---

## Key Results

### 1. Extreme Greed delivered the highest typical PnL efficiency

Insert:

`../outputs/figures/median_daily_pnl_efficiency_by_sentiment.png`

Extreme Greed had median daily realised PnL efficiency of approximately $7,500 per $1M traded, higher than Fear ($4,960), Neutral ($3,436), Greed ($3,041), and Extreme Fear ($3,161).

Kruskal-Wallis testing showed a significant overall difference across sentiment regimes:

- H = 17.10
- p = 0.0018

Holm-corrected pairwise tests showed Extreme Greed was significantly higher than:

- Greed: p = 0.0008
- Neutral: p = 0.0342

---

### 2. Extreme Greed had the highest profitable-day consistency

Insert:

`../outputs/figures/profitable_day_rate_by_sentiment.png`

Extreme Greed produced profitable realised PnL on 87.7% of active trading days, compared with 72.5% during Greed and 73.6% during Fear.

---

### 3. Typical trade sizes were larger during Fear

Insert:

`../outputs/figures/median_trade_size_by_sentiment.png`

Median trade size was highest during Extreme Fear ($766) and Fear ($736), while Extreme Greed had the smallest median trade size ($500).

This reflects trade-size exposure, not leverage.

---

### 4. Traders opened relatively more shorts during Greed

Insert:

`../outputs/figures/long_trade_share_by_sentiment.png`

Long openings were most common during Extreme Fear (68.8%) but fell below 50% during Greed (42.3%) and Extreme Greed (45.1%).

This indicates relatively more short-oriented or contrarian positioning in optimistic sentiment periods.

---

### 5. Long closures had better win rates than short closures

Insert:

`../outputs/figures/long_short_win_rate_by_sentiment.png`

Closed long positions had higher win rates than closed short positions in every sentiment category.

---

### 6. Top accounts materially influenced total PnL

Insert:

`../outputs/figures/top5_pnl_concentration_by_sentiment.png`

The top five accounts generated 65.8%–80.5% of positive account-level PnL, showing that aggregate returns were not evenly distributed.

After removing the same five highest-PnL accounts globally, Extreme Greed still had the highest PnL efficiency ($12,924 per $1M volume). This suggests the result was not solely caused by the top accounts.

---

## Strategy Implications

1. Use market sentiment as a regime feature rather than a standalone trading signal.
2. Extreme Greed may be associated with higher realised-PnL efficiency in this sample, but strategies should use strict risk limits.
3. Monitor trade-size exposure during Fear and Extreme Fear, where typical order size was larger.
4. Evaluate short-side strategies carefully because closed long positions had better win rates throughout the sample.
5. Track trader-level performance separately because a few accounts materially influence aggregate results.

---

## Limitations

- Results are based on 32 Hyperliquid accounts.
- The analysis shows associations, not causation.
- Sentiment was matched to the date of the trade record, including closing-date analysis for realised PnL.
- Extreme Fear has only 14 active trading days.
- Leverage and account-capital data were not reliably available.
- Fee treatment in `closed_pnl` was not confirmed, so PnL was not adjusted by fees.

---

## Conclusion

In this Hyperliquid sample, Extreme Greed was associated with the highest and most statistically supported realised-PnL efficiency. The effect persisted after removing the five highest-PnL accounts, although returns remained concentrated among a small set of traders.