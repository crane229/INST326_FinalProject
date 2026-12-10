import random
from events import MarketEvent

class Stock:
  """Represents a stock that can be bought on the market"""
  
  def __init__(self, ticker:str, price:float, volatility, sector:str):
    """Initializes a stock.
    Args:
      ticker: Stock name
      price: The default price
      volatility: How much the price can change
      sector: The type of company
    """
    self.ticker = ticker
    self.price = price
    self.volatility = volatility
    self.sector = sector
    self.price_history = [price]

  def update_price(self, event:MarketEvent):
    self.price = random.uniform(1 - self.volatility, 1 + self.volatility)
    if self.sector == event.sector:
      self.price *= (1 + event.impact)
      
    self.price_history.append(self.price)

def manage_stock_list(stock_list):
  """Organizes stocks into a dictionary using their ticker symbols."""
  stocks ={}
  for stock in stock_list:
    stocks[stock.ticker] = stock
  return stocks

def update_stock_information(stocks, ticker, new_sector=None, new_volatility=None):
  """Updates a stock's sector or volatility using its ticker symbol."""
  if ticker not in stocks:
    return False
  stock = stocks[ticker]
  if new_sector is not None:
    stock.sector = new_sector
  if new_volatility is not None:
    stock.volatility = new_volatility
  return True

def filter_stocks(stocks, sector=None, max_price=None, max_volatility=None):
  """Filters available stocks based on sector, price, and volatility."""
  filtered_stocks = [
    stock for stock in stocks.values()
    if (sector is None or stock.sector.lower() == sector.lower())
    and (max_price is None or stock.price <= max_price)
    and (max_volatility is None or stock.volatility <= max_volatility)
  ]
  return filtered_stocks
