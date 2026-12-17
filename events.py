import random

SOURCES = [
    ("Wall Street Bets", 0.25, 0.20, 0.30),
    ("Twitter", 0.35, 0.10, 0.24),
    ("Trading Blog", 0.55, 0.10, 0.20),
    ("Newsletter", 0.70, 0.10, 0.16),
    ("Bloomberg", 0.85, 0.10, 0.12),
]

SECTORS = ["Tech", "Health", "Energy", "Finance", "Consumer Goods"] 

class MarketEvent:
    """
    Represents a market event that can be revealed.
    """
    def __init__(self, headline: str, sector: str, impact: float, is_true: bool):
        """
        Initializes a new market event.
        
        Args:
            headline: The headline of the market event.
            sector: The sector the event would affect
            impact: The percentage increase or decrease on the affected stocks
            is_true: Whether the market event is true or false.
        """
        self.headline = headline
        self.is_true = is_true
        self._sector = sector
        self._impact = impact

    @property
    def sector(self):
        """
        Returns the sector of the market event.
        """
        return self._sector
    
    @property
    def impact(self):
        """
        Returns the impact of the market event.
        """
        return self._impact
    
    def reveal(self):
        """
        Reveals the market event.

        Returns:
            Whether the market event is true or false.
        """
        return self.is_true

    def move(self):
        """
        Returns the amount of movement claimed by the event if it is true. 60% of it the other way if false.
        Author Lavindeep Dhillon
        Technique 1: conditional expression
        """
        return self.impact if self.is_true else -self.impact * 0.6

def make_rumor():
    """
    Generate a rumor about a random sector from a random source.
    Author Lavindeep Dhillon
    Technique 6: sequence unpacking
    """
    source, reliability, low, high = random.choice(SOURCES)
    sector = random.choice(SECTORS)
    impact = random.uniform(low, high) * random.choice([1, -1])
    verb = "rally" if impact > 0 else "fall"
    headline = f"{source} (right {reliability:.0%} of the time) says {sector} stocks will {verb} {abs(impact):.0%}"

    return MarketEvent(headline, sector, impact, random.random() < reliability)


class Insider:
    """
    Represents an insider who offers confidential market information.
    Author Kaylah Jeter
    """
    def __init__(self, offer_chance = 0.20, catch_chance = 0.15):
        """
        Allows insider information and a chance to be caught.
        Author Kaylah Jeter
        """
        self.offer_chance = offer_chance
        self.catch_chance = catch_chance
        self.event = None

    def offer(self, events):
        """ 
        Randomly determines whether to offer insider information.
        Author Kaylah Jeter
        """
        if not events or random.random() >= self.offer_chance:
            self.event = None
            return False
        self.event = random.choice(events)
        return True

    def accept(self):
        """
        Determines whether the player gets caught accepting insider information.
        Author Kaylah Jeter
        """
        if self.event is None:
            return None
        if random.random() < self.catch_chance:
            return False
        self.catch_chance = min(1.0, self.catch_chance + 0.15)
        return True
