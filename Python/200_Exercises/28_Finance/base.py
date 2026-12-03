#Run "pip install yfinance" in a terminal

import yfinance as yf

stock = yf.Ticker("GOOGL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("GOOGL Current Price:", current_price)

stock = yf.Ticker("DISO.PVT")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("DISO.PVT Current Price:", current_price)

stock = yf.Ticker("DIS")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("DIS Current Price:", current_price)

stock = yf.Ticker("AAPL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("AAPL Current Price:", current_price)

stock = yf.Ticker("TGT")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("TGT Current Price:", current_price)

stock = yf.Ticker("AMD")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("AMD Current Price:", current_price)

stock = yf.Ticker("AMZN")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("AMZN Current Price:", current_price)

stock = yf.Ticker("JPM")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("JPM Current Price:", current_price)

stock = yf.Ticker("OPAI.PVT")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("OPAI.PVT Current Price:", current_price)

stock = yf.Ticker("NVDA")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("NVDA Current Price:", current_price)