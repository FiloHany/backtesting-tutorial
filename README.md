# Backtesting tutorial

RSI strategies written while learning [backtesting.py](https://kernc.github.io/backtesting.py/), run on the library's sample Google stock data.

| File | Idea |
| :-- | :-- |
| `example.py` | Buy when RSI is low, close a set number of bars after it crosses the upper bound |
| `buy_sell.py` | Long and short on RSI crossovers |
| `tp_sl.py` | RSI entry with a fixed take profit and stop loss |
| `multi_timeframe.py` | Daily RSI entry filtered by weekly RSI |

The `.html` files are saved result charts. Open them in a browser.

```bash
pip install backtesting TA-Lib seaborn matplotlib
python example.py
```

These are learning exercises. The parameters were tuned on the same data they were tested on, so the charts say nothing about live performance.
