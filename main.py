from Market import Stock, manage_stock_list
from Portfolio import Portfolio

def main():
  """Starts the stock market simulation game."""
  stock_list = [
    Stock("AAPL", 150, 0.15, "Technology"),
    Stock("MSFT", 100, 0.2, "Technology"),
    Stock("AMZN", 125, 0.25, "Retail")
  ]
  stocks= manage_stock_list(stock_list)
  player= Portfolio()
  print ("Welcome to the Stock Market Simulator")
 
  print ("\nAvailable stocks:")
  for ticker, stock in stocks.items():
    print(f"{ticker}: ${stock.price:.2f}")

  print(f"\nYour starting cash: ${player.cash:.2f}")

if __name__ == "__main__":
  main()
