from backtesting import Backtest, Strategy
from backtesting.test import GOOG
from backtesting.lib import crossover, plot_heatmaps, resample_apply
import talib
import seaborn as sns
import matplotlib.pyplot as plt

def optim_func(series):

    if series["# Trades"] < 10:
        return -1
    
    return series['Equity Final [$]'] / series['Exposure Time [%]']


class RsiOscillator(Strategy):

    upper_bound = 70
    lower_bound = 30
    rsi_window = 14

    def init(self):
        self.daily_rsi = self.I(talib.RSI, self.data.Close, self.rsi_window)
        self.weekly_rsi = resample_apply(
            "W-FRI", talib.RSI, self.data.Close, self.rsi_window
        )

    
    def next(self):
        if (crossover(self.upper_bound, self.daily_rsi)
            and self.weekly_rsi[-1] > self.upper_bound):
            self.position.close()

        elif (crossover(self.daily_rsi, self.lower_bound)
              and self.weekly_rsi[-1] < self.lower_bound):
            self.buy()

bt = Backtest(GOOG,RsiOscillator,cash=10_000)
# stats, heatmap = bt.optimize(
#     upper_bound= range(55, 85, 5),
#     lower_bound= range(10, 45, 5),
#     rsi_window= range(10,30,1),
#     maximize= optim_func,
#     constraint= lambda param: param.upper_bound > param.lower_bound,
#     return_heatmap= True
# )
# print(stats)
# bt.plot()
# print(heatmap)

# plot_heatmaps(heatmap, agg='mean')

stats = bt.run()
bt.plot()
print(stats)