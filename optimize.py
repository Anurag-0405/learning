import numpy as np
import pandas as pd

prices = pd.read_csv("prices.csv", index_col=0)
returns = prices.pct_change().dropna()
train = returns.iloc[:int(len(returns) * 0.7)]        # first 70% only

np.random.seed(1)
best_score = -999
for i in range(5000):
    w = np.random.dirichlet(np.ones(3))               # random weights, total 100%
    ret = (train.mean() @ w) * 252
    risk = np.sqrt(w @ train.cov() @ w * 252)
    if ret / risk > best_score:                       # return per unit of risk
        best_score, best_w = ret / risk, w

print("Best mix (%):")
for name, weight in zip(train.columns, best_w):
    print(name, round(weight * 100, 1))
np.savetxt("weights.txt", best_w)                     # saved for Part 3