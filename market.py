import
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

  def update_price(self, change):
    self.price += change #temporary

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
