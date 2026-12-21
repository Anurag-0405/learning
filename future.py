import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

prices = pd.read_csv("prices.csv", index_col=0)
returns = prices.pct_change().dropna()
daily = (returns @ np.loadtxt("weights.txt")).values     # your mix, per day

np.random.seed(1)
days = np.random.choice(daily, size=(5000, 252))         # 5,000 years of 252 days
final = 100000 * (1 + days).prod(axis=1)

print("Bad case (5th percentile):", round(np.percentile(final, 5)))
print("Median:", round(np.median(final)))
print("Good case (95th percentile):", round(np.percentile(final, 95)))
print("Chance of loss (%):", round((final < 100000).mean() * 100, 1))

plt.hist(final, bins=50)
plt.axvline(100000, color="red")
plt.title("Rs 1,00,000 after one year")
plt.show()