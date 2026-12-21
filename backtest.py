import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
returns = prices.pct_change().dropna()
test = returns.iloc[int(len(returns) * 0.7):]        # unseen last 30%

best = test @ np.loadtxt("weights.txt")              # daily return, best mix
equal = test.mean(axis=1)                            # daily return, equal mix

growth = pd.DataFrame({"Best mix": (1 + best).cumprod(),
                       "Equal mix": (1 + equal).cumprod()})

print("Value of Rs 1 at the end:")
print(growth.iloc[-1].round(3))
growth.plot(title="Backtest: growth of Rs 1")
plt.show()