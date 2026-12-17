# INST326_FinalProject
# INST326_FinalProject
# Stock Market Simulation Game
## Project Overview
The stock market simulation game is a text based python game that allows players to experience simulated stock market trading. Players begin with a set amount of cash and can buy, sell, or hold stocks across ten trading sessions.
As you play the game prices fluctuate based on market volatility and events. Players encounter public rumors, insider information, and unusual market activity that can influence stock prices.
At the end of the game, the players final portfolio performance is compared to a buy and hold investment strategy to determine whether the player outperformed the market.
## Repository File Descriptions
### main.py
Runs the game, loads initial stock data from stocks.json, manages the ten trading sessions, handles player interaction, and displays the final results.
### stocks.json
Stores the initial data for all six stocks, including ticker symbols, starting prices, volatility, and sectors. The load_stocks() function in main.py reads this file and creates Stock objects when the game starts.
### market.py
Contains the Stock class and functions for managing stocks, filtering stocks, and updating the market.
### portfolio.py
Manages the players cash, stock holdings, transactions, and portfolio value.
### events.py
Handles market events, rumors, and insider information.
### unusual_events.py
Handles unusual market activity, including influencer posts and whale behavior.
### test_events.py
Contains automated tests for market event, stock purchases, and stock price updates.
## Requirements and Setup
This project requires Python 3.13.5 to run.
The automated tests require pytest 9.1.1
To start the game, open terminal in the project directory and enter python main.py.
## How to Play
The game begins by asking you if you'd like to filter your stocks by sector, maximum stock prices, and maximum volatility, or not at all. It goes on to show the available stocks and their current prices. The player starts with $10,000 and you can choose to buy, sell, or hold stocks during each trading session.
When buying or sellin, the player enters the stock ticker and the numbers of shares they want to trade. The game checks whether the transaction can be completed and shows a success or fail message.
Players recieve public market rumors each trading session. These rumors may be true or false. Players may also be offered insider information, which they can choose to accept or reject. If they were to accept they risk the chance of being caught and immediately losing the game. Unusual market events, such as influencer posts and whale activity can also affect stock prices.
The games has ten trading sessions. At the end of each session, the players remaining cash, stocks, transaction history, and total portfolio values are shown.
At the end of the game the players performance is compared to a buy and hold strategy to determine who recieve the higher amount of money.
## Testing
Automated tests are included in test_events.py. The tests use pytest to check important game functions and behaviors.

The tests cover-

Market event creation, attributes, and the reveal method.

Purchasing stocks, including checking the cash decreases and shares are added to the players holdings.

Stock price updates within the expected volatility range.

Stock price behavior at the minimum price boundary of 0.01.

The Manual testing we completed were-

Entering invalid information during gameplay to check whether the game displayed an error message and allowed us to try again with valid inputs

We played through a complete game to check that all ten sessions ran correctly and that the final portfolio results were displayed.

## Annotated Bibliography

## Graded Guide
Python version: 3.13.5

Dependencies: Pytest 9.1.1 is required for automated tests.

Setup and Launch: Open terminal in the project directory and run the game using python main.py. To run automated tests use python -m pytest.

Gameplay: The game consists of ten sessions. Players can buy, sell, or hold stocks, respond to market events, and monitor theur portfolio. The game ends after the final session or if your caught taking insider info.

Core Features: The game includes stock purchases and sales, portfolio tracking, changing stock prices, public rumors, insider information, and unusual market events. 

Original Algorithm: The stock price update algorithm is implemented in the Stock.update_price() method in market.py. It calculates a random price change based on the stock's volatility and applies relevant market events using MarketEvent.move(). The updated stock price cannot fall below $0.01 and is recorded in the price history.

Worked Example: If a stock starts at $100, receives a random price change of +2%, and is affected by a true market event with a +5% impact, the updated price is $100 × (1 + 0.02 + 0.05) = $107

Attribution and testing: The groups contribution records are maintained in contributions.csv.
Automated and manual testing are explained in earlier the earlier testing section.

