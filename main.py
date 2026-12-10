from market import Stock, manage_stock_list
from portfolio import Portfolio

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
  ticker = input("\nWhich stock would you like to buy? ").upper()
  
  if ticker in stocks:
    print(f"You selected {ticker} at ${stocks[ticker].price:.2f} per share.")
    try:
      quantity = int(input("How many shares would you like to buy? "))
      successful_purchase = player.buy_stock(
        ticker,
        stocks[ticker].price,
        quantity
      )
      if successful_purchase:
        print(f"\nPurchase successful You bought {quantity} shares of {ticker}.")
      else:
        print("\nPurchase failed. Check your cash and quantity.")
    except ValueError:
      print("\nInvalid quantity. Please enter a whole number.")
  else:
    print("Sorry, that stock is not available.")
    
  print("\nYour updated portfolio:")
  print(f"Remaining cash: ${player.cash:.2f}")

  if player.holdings:
    for ticker, quantity in player.holdings.items():
      print(f"{ticker}: {quantity} shares")
  else:
    print("You dont own any stocks yet.")
      
  prices = {
    ticker: stock.price 
    for ticker, stock in stocks.items()
  }
  
  net_worth = player.analyze_portfolio(prices)
  print(f"Your total portfolio value: ${net_worth:.2f}")

if __name__ == "__main__":
  main()
