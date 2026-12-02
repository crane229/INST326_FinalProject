class Portfolio:
    """Represents a player's investment portfolio."""

    def __init__(self, cash=10000):
        self.cash = cash
        self.holdings = {}

    def buy_stock(self, symbol, price, quantity):
        """Purchase stocks if sufficient cash is available."""

        if price <= 0 or quantity <= 0:
            return False

        total_cost = price * quantity

        if total_cost > self.cash:
            return False

        self.cash -= total_cost
        self.holdings[symbol] = (
            self.holdings.get(symbol, 0) + quantity
        )

        return True

    def analyze_portfolio(self, prices):
        """Calculate the total value of the portfolio."""

        stock_value = 0
        
        for symbol, quantity in self.holdings.items():
            stock_value += quantity * prices[symbol]

        return self.cash + stock_value
