import random
from events import MarketEvent

class Stock:
  """
  Represents a stock that can be bought on the market
  """
  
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

  def update_price(self, events: list[MarketEvent]):
    """
    Updates the stock prices using random volatility and applicable market events. Events affecting the stocks sector are added to the 
    random price change before the new price is calculated. The price is prevented from falling below 0.01, and the updated price is added to
    the stocks price history.
    Author Suhani Rathi
    Required technique: generator expression
    """
    change = random.uniform(-self.volatility, self.volatility)
    change += sum(event.move() for event in events if event.sector == self.sector)
    self.price = max(0.01, self.price * (1 + change))
    self.price_history.append(self.price)

def manage_stock_list(stock_list):
  """
  Organizes stocks into a dictionary using their ticker symbols.
  Author Kaylah Jeter
  """
  stocks ={}
  for stock in stock_list:
    stocks[stock.ticker] = stock
  return stocks

def update_stock_information(stocks, ticker, new_sector=None, new_volatility=None):
  """
  Updates a stock's sector or volatility using its ticker symbol.
  Author Kaylah Jeter
  """
  if ticker not in stocks:
    return False
  stock = stocks[ticker]
  if new_sector is not None:
    stock.sector = new_sector
  if new_volatility is not None:
    stock.volatility = new_volatility
  return True

def filter_stocks(stocks, sector=None, max_price=None, max_volatility=None):
  """
  Filters available stocks based on sector, price, and volatility.
  Author Kaylah Jeter
  Required technique- Optional Parameters
  """
  filtered_stocks = [
    stock for stock in stocks.values()
    if (sector is None or stock.sector.lower() == sector.lower())
    and (max_price is None or stock.price <= max_price)
    and (max_volatility is None or stock.volatility <= max_volatility)
  ]
  return filtered_stocks

def update_market(stocks, events, unusual):
  """
  Updates stock prices using volatility, market events, and whale activity.
  """
  for stock in stocks.values():
    stock.update_price(events)
    
  whale = unusual.whale_behavior(stocks)
  
  if whale:
    stock = stocks[whale["ticker"]]
    stock.price = max(0.01, stock.price * (1 + whale["percent_change"]))
    stock.price_history[-1] = stock.price
  return whale
