import random
import json
from market import Stock, manage_stock_list, update_market, filter_stocks
from portfolio import Portfolio
from events import make_rumor, Insider
from unusual_events import UnusualEvents


def load_stocks():
  """
  Load the initial stock data from stocks.json.
  Returns: A list of Stock objects
  Author: Hao Fu
    Required Techniques:
    #4 - With statements
    #12 - JSON operations
  """

  with open("stocks.json", "r") as file:
    data = json.load(file)

  stock_list = []

  for item in data:
    stock = Stock(
      item["ticker"],
      item["price"],
      item["volatility"],
      item["sector"]
    )
    stock_list.append(stock)

  return stock_list

def main():
  """
  Runs the stock market simulation by setting up the game, managing trading sessions, and displaying the final results
  Author Kaylah Jeter and Lavindeep Dhillon
  """
  stock_list = load_stocks()
  
  stocks= manage_stock_list(stock_list)
  player= Portfolio()
  unusual = UnusualEvents()
  insider = Insider()
  start_prices = {}
  for ticker, stock in stocks.items():
    start_prices[ticker] = stock.price
  print ("Welcome to the Stock Market Simulator")
 
  for session in range(1, 11):
    insider.event = None
    print(f"\nSession {session} of 10")
    print(f"\nYour cash: ${player.cash:.2f}")
    print("\nWould you like to filter available stocks?")
    print("1. No, show all stocks")
    print("2. Filter by sector")
    print("3. Filter by maximum price")
    print("4. Filter by maximum volatility")

    filter_choice = input("Choose an option: ")
    if filter_choice == "1":
      available_stocks = list(stocks.values())
    elif filter_choice == "2":
      sector = input("Enter a sector: ")
      available_stocks = filter_stocks(stocks, sector=sector)
    elif filter_choice == "3":
      max_price = float(input("Enter maximum price: $"))
      available_stocks = filter_stocks(stocks, max_price=max_price)
    elif filter_choice == "4":
      max_volatility = float(input("Enter maximum volatility (example: 0.10): "))
      available_stocks = filter_stocks(stocks, max_volatility=max_volatility)
    else:
      print("Invalid choice. Showing all stocks.")
      available_stocks = list(stocks.values())
    print("\nAvailable stocks:")
    for stock in available_stocks:
      print(f"{stock.ticker}: ${stock.price:.2f}")
      
    rumors = [make_rumor(), make_rumor(), make_rumor()]
    post = unusual.influencer_post_event(stocks)
    if post:
      rumors.append(post["event"])
      
    secret_event = make_rumor()
    secret_event.is_true = True
    if insider.offer([secret_event]):
      print("\nAn insider is offering you confidential market information")
      choice = input ("Would you like to accept or reject the offer?").lower()
      if choice == "accept":
        accepted = insider.accept()
        if accepted:
          print("You accepted the insider's offer.")
          print("This information will be true.")
          print(f"Insider information: {insider.event.headline}")
        else:
          print("You were caught accepting insider information")
          print("Game over")
          return
      else:
        print("You rejected the insider's offer.")
        insider.event = None
    market_events = rumors.copy()
    if insider.event is not None and insider.event.is_true:
      market_events.append(insider.event)
    print("\nPublic rumors:")
    for rumor in rumors:
      print(rumor.headline)

    while True:
      action = input("\nBuy, sell, or hold? ").lower()
      if action not in ("buy", "sell"):
        break
      ticker = input(f"\nWhich stock would you like to {action}? ").upper()
      
      if ticker in {stock.ticker for stock in available_stocks}:
        print(f"You selected {ticker} at ${stocks[ticker].price:.2f} per share.")
        try:
          quantity = int(input(f"How many shares would you like to {action}? "))
          if action == "buy":
            successful_trade = player.buy_stock(stocks[ticker], quantity)
          else:
            successful_trade = player.sell_stock(stocks[ticker], quantity)
          if successful_trade:
            print(f"\nTrade successful: {action} {quantity} shares of {ticker}.")
          else:
            print("\nTrade failed. Check your cash and quantity.")
        except ValueError:
          print("\nInvalid quantity. Please enter a whole number.")
      else:
        print("Sorry, that stock is not available.")
    whale = update_market(stocks, market_events, unusual)
    if whale:
      print(whale["headline"])
    print("\n========== Results: ==========")
    for event in market_events:
      print (f"{'TRUE' if event.reveal() else 'FALSE'}: {event.headline}")
    
      
    print("\nYour updated portfolio:")
    print(f"Remaining cash: ${player.cash:.2f}")

    if player.holdings:
      for stock, quantity in player.holdings.items():
        print(f"{stock.ticker}: {quantity} shares")
    else:
      print("You dont own any stocks yet.")
    print("\nTransaction History:")
    if player.transaction_history:
      for transaction in player.transaction_history:
        print(
          f"{transaction['action']} "
          f"{transaction['quantity']} shares of "
          f"{transaction['ticker']} at "
          f"${transaction['price']:.2f} per share "
          f"(Total: ${transaction['total']:.2f})"
        )
    else:
      print("No transactions yet.")
      
    net_worth = player.analyze_portfolio()
    print(f"Your total portfolio value: ${net_worth:.2f}")
    if net_worth <= 0:
      print("\nYour net worth has reached $0, Game Over.")
      return
  
  buy_and_hold = 0
  
  for ticker, stock in stocks.items():
    shares = player.initial_cash / len(stocks) / start_prices[ticker]
    buy_and_hold += shares * stock.price
  buy_and_hold_pct = (buy_and_hold - player.initial_cash) / player.initial_cash * 100
  profit, pct = player.calculate_profit_loss()
  
  print("\n========== Game over! ==========")
  print(f"You finished with ${player.analyze_portfolio():.2f} ({pct:.1f}%).")
  print(f"Buy and hold finished with ${buy_and_hold:.2f} ({buy_and_hold_pct:.1f}%).")
  
  if pct > buy_and_hold_pct:
    print("\n========== You beat the market! ==========\n")
  else:
    print("\n========== The market beat you! ==========\n")

if __name__ == "__main__":
  main()
