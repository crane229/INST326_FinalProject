# INST326_FinalProject
# INST326_FinalProject
# Stock Market Simulation Game
## Project Overview
The stock market simulation game is a text based python game that allows players to experience simulated stock market trading. Players begin with a set amount of cash and can buy, sell, or hold stocks across ten trading sessions.
As you play the game prices fluctuate based on market volatility and events. Players encounter public rumors, insider information, and unusual market activity that can influence stock prices.
At the end of the game, the players final portfolio performance is compared to a buy and hold investment strategy to determine whether the player outperformed the market.
## Repository File Descriptions
### main.py
Runs the game, manages the ten trading sessions, handles player interaction, and displays the final results.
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
To start the game, open terminal in the project directory and enter python -m pytest.
## How to Play
The game begins by showing the available stocks and their current prices. The player starts with $10,000 and you can choose to buy, sell, or hold stocks during each tradind session.
When buying or sellin, the player enters the stock ticker and the numbers of shares they want to trade. The game checks whether the transaction can be completed and shows a success or fail message.
Players recieve public market rumors each trading session. These rumors may be true or false. Players may also be offered insider information, which they can choose to accept or reject. If they were to accept they risk the chance of being caught and immediately losing the game. Unusual market events, such as influencer posts and whale activity can also affect stock prices.
The games has ten trading sessions. At the end of each session, the players remaining cash, stocks, transaction history, and total portfolio values are shown.
At the end of the game the players performance is compared to a buy and hold strategy to determine who recieve the higher amount of money.
