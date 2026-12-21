import yfinance as yf

stocks = ["TCS.NS", "HDFCBANK.NS", "RELIANCE.NS"]
prices = yf.download(stocks, period="5y")["Close"].dropna()
prices.to_csv("prices.csv")                      # saved for the next parts

returns = prices.pct_change().dropna()           # daily returns

print("Yearly return (%)")
print((returns.mean() * 252 * 100).round(2))
print("Volatility, i.e. risk (%)")
print((returns.std() * 252**0.5 * 100).round(2))
print("Worst fall from a peak (%)")
print(((prices / prices.cummax() - 1).min() * 100).round(2))
print("1-day loss limit, 95% VaR (%)")
print((-returns.quantile(0.05) * 100).round(2))