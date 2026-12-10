from market import Stock

class Portfolio:
    """Represents a player's investment portfolio."""

    def __init__(self, cash=10000):
        self.cash = cash
        self.holdings = {}

    def buy_stock(self, stock:Stock, quantity:int):
        """Purchase stocks if sufficient cash is available."""

        if quantity <= 0:
            return False

        total_cost = stock.price * quantity

        if total_cost > self.cash:
            return False

        self.cash -= total_cost
        self.holdings[stock.ticker] = (
            self.holdings.get(stock.ticker, 0) + quantity
        )

        return True

    def analyze_portfolio(self):
        """Calculate the total value of the portfolio."""

        stock_value = 0.0

        for stock, quantity in self.holdings.items():
            stock_value += quantity * stock.price

        return self.cash + stock_value
