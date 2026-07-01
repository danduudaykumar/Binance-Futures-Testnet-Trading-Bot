class TradingBotError(Exception):
    """Base exception for Trading Bot."""
    pass


class ValidationError(TradingBotError):
    """Raised when user input is invalid."""
    pass


class OrderPlacementError(TradingBotError):
    """Raised when Binance rejects an order."""
    pass