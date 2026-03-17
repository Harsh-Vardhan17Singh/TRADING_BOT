import logging

# This function sets up the logging configuration for the trading bot.
# this is used to log API request , responses and errors.


def setup_logging():
    logging.basicConfig(
        filename = "TRADING_BOT.log",
        level = logging.INFO,
        format = "%(asctime)s - %(levelname)s - %(message)s"
    )