import random
from events import MarketEvent


class UnusualEvents:
    """Generates unusual market events that affect the state of the stock market. Author Nassim Crawford"""

    def __init__(
        self,
        whale_chance=0.15,
        whale_min_swing=0.08,
        whale_max_swing=0.70,
        influencer_chance=0.25,
        truth_chance=0.50,
        influencer_min_impact=0.04,
        influencer_max_impact=0.35,
    ):
        self.whale_chance = whale_chance
        self.whale_min_swing = whale_min_swing
        self.whale_max_swing = whale_max_swing
        self.influencer_chance = influencer_chance
        self.truth_chance = truth_chance
        self.influencer_min_impact = influencer_min_impact
        self.influencer_max_impact = influencer_max_impact

    def whale_behavior(self, stocks):
        """An investor with major market swinging potential that can make sudden moves. Author Nassim Crawford"""
        if not stocks or random.random() > self.whale_chance:
            return None

        ticker = random.choice(list(stocks.keys()))
        stock = stocks[ticker]
        action = random.choice(["BUY", "SELL"])
        magnitude = round(random.uniform(self.whale_min_swing, self.whale_max_swing), 4)
        percent_change = magnitude if action == "BUY" else -magnitude
        dollar_change = round(stock.price * percent_change, 2)

        return {
            "triggered": True,
            "ticker": ticker,
            "action": action,
            "percent_change": percent_change,
            "dollar_change": dollar_change,
            "headline": f"Whale Activity: A major investor placed a massive {action} order on {ticker} ({percent_change:+.1%}).",
        }

    def influencer_post_event(self, stocks):
        """A viral post from an influencer that can affect the market. Author Nassim Crawford"""
        if not stocks or random.random() > self.influencer_chance:
            return None

        ticker = random.choice(list(stocks.keys()))
        stock = stocks[ticker]
        is_true = random.random() < self.truth_chance
        bullish_post = random.choice([True, False]) 
        magnitude = round(random.uniform(self.influencer_min_impact, self.influencer_max_impact), 4)
        initial_direction = magnitude if bullish_post else -magnitude
        percent_change = initial_direction
        dollar_change = round(stock.price * percent_change, 2)

        claim = (
            f"skyrocketing demand for {ticker}"
            if bullish_post
            else f"major product issues at {ticker}"
        )
        headline = f"Influencer post goes viral claiming {claim}!"
        event = MarketEvent(headline, stock.sector, percent_change, is_true)

        return {
            "event": event,
            "ticker": ticker, 
            "sector": stock.sector, 
            "percent_change": percent_change, 
            "dollar_change": dollar_change,
        }
