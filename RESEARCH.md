# SOL downside call: decision and evidence

Decision fixed before the entrypoint was written: **$53.90 USD** for the next 24-hour low.

> $53.90 — 19% weekly slide breaks Sunday's floor toward Friday's crash wick.

The reason is ten words. Its dates refer to Sunday **6 December 2026** and Friday **4 December 2026**.

## Public market snapshot

Seven anonymous curl requests started at **2026-12-08T15:02:01Z** and completed by **15:02:04Z**. No API keys were used. Binance USDT prices approximate USD; CoinGecko and Coinbase provide direct USD comparisons.

| Observation | Value |
| --- | --- |
| Binance SOL spot | 58.95 USDT |
| Binance SOL rolling 24h low / high | 58.68 / 62.23 |
| Binance SOL rolling 24h change | −3.676% |
| CoinGecko SOL spot / 7d change | $58.96 / −19.2419% |
| CoinGecko SOL 24h low / high | $58.72 / $61.37 |
| Coinbase SOL spot | $58.90 |
| Binance BTC spot / 24h change | 46,740.56 / +0.013% |
| CoinGecko BTC spot / 7d change | $46,719 / −22.8396% |
| Alternative.me sentiment | 7/100, Extreme Fear, daily observation at 00:00 UTC |
| Simple ATR14 on closed daily candles | 5.177142857142857… |

CoinGecko's observations were updated at **2026-12-08T15:01:54Z**. SOL was weak over the week and still falling on the day while BTC was nearly flat over its rolling day. The sources establish the price trend and fear reading, without establishing a specific news event or liquidation wall.

Nearest support is **58.68**, just 0.27 below spot. Sunday's rebound began at open **56.62**, touched **56.49**, and closed at **61.20** after a **63.00** high. Monday's high was **62.97**, and the rolling high was **62.23**. Saturday's low was **53.02**. Friday's crash candle touched **52.00**. These are candle observations, not orders visible in a current order book.

Sources actually fetched:

- https://data-api.binance.vision/api/v3/ticker/24hr?symbol=SOLUSDT
- https://data-api.binance.vision/api/v3/ticker/24hr?symbol=BTCUSDT
- https://data-api.binance.vision/api/v3/klines?symbol=SOLUSDT&interval=1d&limit=16
- https://data-api.binance.vision/api/v3/klines?symbol=SOLUSDT&interval=1h&limit=169
- https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana,bitcoin&price_change_percentage=24h,7d&sparkline=false
- https://api.coinbase.com/v2/prices/SOL-USD/spot
- https://api.alternative.me/fng/?limit=1&format=json

## Reproducible forecast

For each completed daily candle, true range is the maximum of the high minus low, the absolute high minus previous close, and the absolute low minus previous close. The 23 November close seeds the calculation for **24 November through 7 December**. The incomplete 8 December candle is excluded.

The fourteen true ranges are:

```text
4.12, 5.23, 2.24, 3.81, 2.21, 3.77, 2.70,
2.29, 3.37, 9.18, 17.90, 5.12, 6.51, 4.03
```

Their sum is **72.48**, so the simple ATR14 is **72.48 / 14 = 5.177142857…**. This is a simple average, not Wilder smoothing.

| Calculation | Result |
| --- | --- |
| One full rolling range below the low: 58.68 − (62.23 − 58.68) | 55.13 |
| Most recent bullish daily candle's low | 56.49, Sunday 6 December |
| Half an ATR below that base: 56.49 − (72.48 / 14) / 2 | 53.901428571… |
| Lower projection, rounded to cents with ROUND_HALF_UP | **53.90** |

The half-ATR extension expresses a deliberate bearish overshoot assumption during a falling week. The price remains above the observed Saturday and Friday crash lows. The reason says price moves **toward** Friday's wick; it does not claim the wick has already been reached. A whole-ATR extension would push below Friday's low and is not the selected assumption.

The code recalculates the true ranges and finds the latest bullish daily candle using close greater than open. It does not store the final forecast as a print-only constant. The weekly decline rounds to **19%** for the reason.

## Rival research and positioning

All **866** supplied rival texts were read and matched to the competition's submissions. Their order is chronological. At research time the blind-round count was zero and the board was hidden, so no actual top-ranked entrant or winner was available.

The audit found **455 exact numerical calls** and **411 texts without an extractable exact call**. Literal price tokens were preserved: **47** called below $10, often with what appeared to be missing leading digits, and one called $141.38. A stop threshold, an entry mentioning the $2 prize, and “under 2” without an exact price were excluded from exact-call statistics.

Across the 455 calls, median was **$56.42**, range **$0.40–$141.38**, and mode **$57.40 (23)**. All 455 used two decimal places; none used one decimal or an exact whole-dollar call. The 407 calls between $40 and $80 had median **$56.50**, inclusive quartiles **$55.40 / $57.40**, and range **$49.85–$58.90**. Of that cohort, **42** were below $54, **94** were $54–under $56, **248** were $56–under $58, and **23** were at least $58.

Concrete rival reads included calls at 56.42 tied to the 56.49 Sunday low, a 55.06 double-rejection range projection, a 58.22 ATR-based downside call, a 55.16 retracement call, a fully stated 57.97 half-retracement equation, and a 53.84 call reopening the 53.02 crash zone. Eighteen full rival quotations and the per-line extraction audit were recorded in the builder's research work before implementation. Common language included liquidation/sweep/flush in **134** texts and breakdown language in **124**; these nonexclusive keyword counts cover the complete 866-text file.

Our target is **4.60% below the 56.50 cohort median**, **4.47% below the 56.42 raw median**, and **8.57% below the 58.95 spot snapshot**. No rival in the supplied file used 53.90. Precision alone is common, so this call pairs a deeper position with the observable weekly decline and Sunday's rebound floor, backed by the ATR calculation.

## Gate and delivery

The task requires a new public repository created after **2026-12-08T14:10:04Z**, an OSI license, full branch-reachable commit SHA, entrant ownership, README badges, and GitHub About branding. The program runs offline within 60 seconds on 1 CPU and 512 MB. Its UTF-8 `/output/entry.txt` must contain **1–180 characters** and pass two-run determinism. The same single line goes to stdout.

The house judge compares one price and a short concrete reason, specificity before boldness before earned reasoning. It ranks the recorded paired verdicts, rather than measuring a future price error. Blind-round cutoffs are **8 December 22:10:02.666Z**, **9 December 06:10:01.333Z**, and **9 December 14:10:00Z**. Entry quota is five per UTC day, fee zero, and payouts are $1 / $0.60 / $0.40. This repository represents one calculated call, with a fixed research horizon of **8 December 15:02 UTC through 9 December 15:02 UTC**.
