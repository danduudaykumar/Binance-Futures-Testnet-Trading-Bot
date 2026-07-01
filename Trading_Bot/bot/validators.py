from bot.exceptions import ValidationError


def validate_side(side: str):

    side = side.upper()

    if side not in ("BUY", "SELL"):
        raise ValidationError(
            "Invalid side. Use BUY or SELL."
        )

    return side


def validate_order_type(order_type: str):

    order_type = order_type.upper()

    if order_type not in ("MARKET", "LIMIT"):
        raise ValidationError(
            "Invalid order type. Use MARKET or LIMIT."
        )

    return order_type


def validate_quantity(quantity: float):

    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero."
        )

    return quantity


def validate_price(price):

    if price is None:
        raise ValidationError(
            "Price is required for LIMIT orders."
        )

    if price <= 0:
        raise ValidationError(
            "Price must be greater than zero."
        )

    return price