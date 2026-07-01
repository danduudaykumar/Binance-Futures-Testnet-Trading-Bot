import argparse

from bot.client import BinanceClient
from bot.orders import OrderService
from bot.validators import *

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    qty = validate_quantity(args.quantity)

    client = BinanceClient().client
    service = OrderService(client)

    print("========== ORDER ==========")
    print(f"Symbol : {args.symbol}")
    print(f"Side   : {side}")
    print(f"Type   : {order_type}")
    print(f"Qty    : {qty}")

    if order_type == "MARKET":
        result = service.place_market(
            args.symbol,
            side,
            qty
        )

    else:

        price = validate_price(args.price)

        print(f"Price  : {price}")

        result = service.place_limit(
            args.symbol,
            side,
            qty,
            price
        )

    print("\nSUCCESS")
    print("Order ID:", result["orderId"])
    print("Status:", result["status"])
    print("Executed Qty:", result["executedQty"])
    print("Avg Price:", result.get("avgPrice"))

except Exception as e:

    print("FAILED")
    print(e)