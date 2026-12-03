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
