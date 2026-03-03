import requests

API_KEY = "X9UT0G9G14BUS87L" # Get API Key

api_url = "https://www.alphavantage.co/" # Find a base URL

symbol = "AMZN"


def get_stock_market_data(symbol):
     query = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"

     response = requests.get(url = api_url + query)
     print(response.json())
     for key, value in response.json().items():
          if is_timeseries:
               print(key, value)
          else:
               if key == "Time Series (Daily)":
                    continue

symbol = input("Enter the symbol you want to get the data for(IBM, AMZN, GOOGL, MSFT, etc.): ")
is_timeseries = True

get_stock_market_data(symbol)