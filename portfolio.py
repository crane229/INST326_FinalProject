from market import Stock

class Portfolio:
    """Represents a player's investment portfolio."""

    def __init__(self, cash=10000):
        self.initial_cash = cash
        self.cash = cash
        self.holdings = {}
        self.transaction_history = []

    def buy_stock(self, stock:Stock, quantity:int):
        """Purchase stocks if sufficient cash is available."""

        if quantity <= 0:
            return False

        total_cost = stock.price * quantity

        if total_cost > self.cash:
            return False

        self.cash -= total_cost
        self.holdings[stock] = (
            self.holdings.get(stock, 0) + quantity
        )

        self.transaction_history.append({
            "action": "BUY",
            "ticker": stock.ticker,
            "quantity": quantity,
            "price": stock.price,
            "total": total_cost
        })
        return True

    def sell_stock(self, stock: Stock, quantity: int):
        """Sell stocks if sufficient shares are available.

        Author: Hao Fu

        Args:
            stock (Stock): The stock to sell.
            quantity (int): Number of shares to sell.

        Returns:
            bool: True if the sale is successful,
            otherwise False.
        """

        if quantity <= 0 or stock.price <= 0:
            return False

        owned = self.holdings.get(stock, 0)

        if quantity > owned:
            return False

        total_revenue = stock.price * quantity

        # Add revenue to available cash.
        self.cash += total_revenue

        # Update the remaining holdings.
        self.holdings[stock] -= quantity

        # Remove the stock if no shares remain.
        if self.holdings[stock] == 0:
            del self.holdings[stock]

        self.transaction_history.append({
            "action": "SELL",
            "ticker": stock.ticker,
            "quantity": quantity,
            "price": stock.price,
            "total": total_revenue
        })

        return True

    def analyze_portfolio(self):
        """Calculate the total value of the portfolio."""

        stock_value = 0.0

        for stock, quantity in self.holdings.items():
            stock_value += quantity * stock.price

        return self.cash + stock_value

    def calculate_profit_loss(self):
        """Calculate the total profit or loss and return rate.

        Author: Hao Fu

        Returns:
            tuple: Total profit or loss and percentage return.
        """

        current_value = self.analyze_portfolio()

        # Calculate profit or loss.
        profit_loss = current_value - self.initial_cash

        # Calculate percentage return.
        # Handle zero initial cash to avoid division by zero.
        if self.initial_cash == 0:
            return_rate = 0.0
        else:
            return_rate = (profit_loss / self.initial_cash) * 100

        return profit_loss, return_rate
