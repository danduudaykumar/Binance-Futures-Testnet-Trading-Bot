import os

from dotenv import load_dotenv
from binance.client import Client

from bot.exceptions import TradingBotError

load_dotenv()


class BinanceClient:

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise TradingBotError(
                "Missing Binance API credentials."
            )

        self.client = Client(
            api_key,
            api_secret,
            testnet=True
        )

        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )