
import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv(r"C:/Users/tharu/OneDrive/Documents/reliance_1year_stock_data.csv")
print(data.head())
data['Date'] = pd.to_datetime(data['Date'])
# Sort by date
data = data.sort_values('Date')
# Plot Closing Price
plt.figure()
plt.plot(data['Date'], data['Close'])
plt.title("Stock Closing Price Over Time")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Plot Moving Average
data['MA_10'] = data['Close'].rolling(window=10).mean()
plt.figure()
plt.plot(data['Date'], data['Close'], label='Close Price')
plt.plot(data['Date'], data['MA_10'], label='10-Day Moving Average')
plt.title("Moving Average Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.figure()
plt.bar(data['Date'], data['Volume'])
c