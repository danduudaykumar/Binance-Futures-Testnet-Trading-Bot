from binance.exceptions import BinanceAPIException

from bot.exceptions import OrderPlacementError
from bot.logging_config import logger


class OrderService:

    def __init__(self, client):
        self.client = client

    def place_market(self, symbol, side, quantity):

        try:

            logger.info(
                f"MARKET ORDER: {symbol} {side} {quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(response)

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise OrderPlacementError(
                f"Market order failed: {e.message}"
            )

    def place_limit(self, symbol, side, quantity, price):

        try:

            logger.info(
                f"LIMIT ORDER: {symbol} {side} {quantity} @ {price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(response)

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise OrderPlacementError(
                f"Limit order failed: {e.message}"
            )