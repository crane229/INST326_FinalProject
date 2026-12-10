from events import MarketEvent

def test_market_event():
    """
    Test the market event.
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