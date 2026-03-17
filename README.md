                    ---------<<<  TRADING BOT - BINANCE FUTURES TESTNET   >>>----------

Overview  --->>

This is a Python-based CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

Features  --->>

1.Place MARKET and LIMIT orders
2.Supports BUY and SELL
3.CLI-based input 
4.Input Validation
5.Logging of API request,responses and Error
6.Graceful error handling with fallback simulation

TECH STACK --->>

1.Python 3.x
2.python-binance
3.argparse
4.logging

Setup --->>

1.Clone repository:
  git clone <repo_link>
  cd trading_bot

2.Create Virtual Environment:
  python -m venv .venv
  .\.venv\Scripts\activate

3.Install Dependencies:
  pip install -r requirements.txt

4.Create .env file:
  BINANCE_API_KEY = your_key
  BINANCE_API_SECRET = your_secret

USAGE --->

Market Order:

  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quatity 0.001

Limit Order:

  python cli.py --symbol BTCUST --side SELL --type LIMIT --quantity 0.001 --price 60000

NOTES :
  -If API keys are Invalid or unavailable , the system falls back to simulated response
  -All API and interactions are logged in TRADING_BOT.log
  - In this Api Keys are not included due to safety concerns

ASSUMPTIONS:
  - Binance Testnet/Demo API are not always Accessible
  - Fallback mechanism ensures functionality for evalution

LOGS:
  Log File : TRADING_BOT.log 



