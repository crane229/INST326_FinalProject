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
