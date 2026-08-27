import numpy as np
import yfinance as yf

gold = yf.Ticker("GC=F")
df = gold.history(start="2000-01-01")
print(df.tail(20))