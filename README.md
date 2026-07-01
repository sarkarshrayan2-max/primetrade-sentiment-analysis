# Bitcoin Sentiment vs Hyperliquid Trader Performance

## Objective

This project analyses the relationship between Bitcoin market sentiment and historical trader performance on Hyperliquid.

The goal is to determine whether trader profitability, trade size, directional positioning, and trading efficiency vary across:

- Extreme Fear
- Fear
- Neutral
- Greed
- Extreme Greed

---

## Datasets

### 1. Bitcoin Fear & Greed Index
Daily Bitcoin market sentiment data containing:

- `date`
- `value`
- `classification`

### 2. Hyperliquid Historical Trader Data
Trade-level data containing fields such as:

- `account`
- `coin`
- `execution_price`
- `size_usd`
- `side`
- `timestamp_ist`
- `direction`
- `closed_pnl`
- `fee`

The raw datasets were merged using the trading date extracted from `Timestamp IST`.

---

