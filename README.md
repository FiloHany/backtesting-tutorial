<img src=".github/banner.svg" width="100%" alt="Backtesting Tutorial: Four small RSI strategies, from first signal to multi-timeframe.">

# Backtesting Tutorial

Short, readable examples written while learning [backtesting.py](https://kernc.github.io/backtesting.py/). Every script runs on the library's sample Google stock data, so there is nothing to download.

RSI is a 0 to 100 score of how fast a price has moved. A low score suggests a recent fall, a high score a recent rise.

## The examples

| Step | File | What you learn |
| :-- | :-- | :-- |
| 1 | [`example.py`](example.py) | Buy on low RSI, close a few bars after it turns high |
| 2 | [`buy_sell.py`](buy_sell.py) | Trade both directions on RSI crossovers |
| 3 | [`tp_sl.py`](tp_sl.py) | Add a take profit and a stop loss |
| 4 | [`multi_timeframe.py`](multi_timeframe.py) | Filter daily signals with the weekly RSI |

## Run it

```bash
pip install backtesting TA-Lib seaborn matplotlib
python example.py
```

Each run prints the statistics and opens an interactive chart. The `.html` files are charts saved from earlier runs. Download one and open it in a browser.

## Read the results carefully

The saved charts use settings tuned on the same data they were tested on. That always looks good and says nothing about live trading. For a study that handles this properly, see [gold-strategy-research](https://github.com/FiloHany/gold-strategy-research).

---

Built by [Filopater Hany](https://github.com/FiloHany) · [LinkedIn](https://linkedin.com/in/filo-hany)
