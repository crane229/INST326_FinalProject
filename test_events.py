from events import MarketEvent
from market import Stock
from portfolio import Portfolio

def test_market_event():
    """
    Test the market event.
    Author Lavindeep
    """
    true_event = MarketEvent("The sky is blue", "Tech", 0.1, True)
    false_event = MarketEvent("The sky is red", "Tech", 0.1, False)

    # Testing reveal method
    assert true_event.reveal() == True
    assert false_event.reveal() == False

    # Testing headline and is_true attributes
    assert true_event.headline == "The sky is blue"
    assert false_event.headline == "The sky is red"
    assert true_event.is_true == True
    assert false_event.is_true == False

def main():
    test_market_event()

if __name__ == "__main__":
    main()


def test_buy_stock():
    """
    Tests that buying stock decreases cash and adds shares to holding.
    Author Kaylah Jeter
    """
    player = Portfolio()
    stock = Stock("NVDA", 100.00, 0.10, "Tech")
    initial_cash = player.cash
    result = player.buy_stock(stock, 2)

    assert result == True
    assert player.cash == initial_cash - 200.00
    assert player.holdings[stock] == 2

def test_update_stock_price():
    """
    Tests that a stock price changes within the correct volatility range.
    Author Kaylah Jeter
    """
    stock = Stock("NVDA", 100.00, 0.10, "Tech")
    stock.update_price([])

    assert 90.00 <= stock.price <= 110.00
    assert stock.price_history[-1] == stock.price

def test_stock_price_boundary():
    """
    Tests that a stock price cannot fall below 0.01
    Author Kaylah Jeter
    """
    stock = Stock("NVDA", 0.01, 0.0, "Tech")
    stock.update_price([])

    assert stock.price == 0.01
    assert stock.price_history[-1] == 0.01
