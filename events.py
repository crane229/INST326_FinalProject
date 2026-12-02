class MarketEvent:
    """
    Represents a market event that can be revealed.
    """
    def __init__(self, headline: str, is_true: bool):
        """
        Initializes a new market event.
        
        Args:
            headline: The headline of the market event.
            is_true: Whether the market event is true or false.
        """
        self.headline = headline
        self.is_true = is_true

    def reveal(self):
        """
        Reveals the market event.

        Returns:
            Whether the market event is true or false.
        """
        return self.is_true
