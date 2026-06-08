import argparse

from bot.client import get_client
from bot.orders import place_order

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

from bot.logging_config import setup_logger

setup_logger()


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required for LIMIT orders"
    )

    args = parser.parse_args()

    # Validation
    try:

        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        if (
            args.type == "LIMIT"
            and args.price is None
        ):
            raise ValueError(
                "Price is required for LIMIT orders"
            )

    except ValueError as e:

        print(f"\n❌ Validation Error: {e}")
        return

    client = get_client()

    # Request Summary
    print("\n" + "=" * 40)
    print("ORDER REQUEST")
    print("=" * 40)

    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")

    if args.price:
        print(f"Price    : {args.price}")

    # Place Order
    try:

        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

    except Exception as e:

        print(f"\n❌ Order Failed: {e}")
        return

    print("\n✅ Order submitted successfully!")

    # Response Summary
    print("\n" + "=" * 40)
    print("ORDER RESPONSE")
    print("=" * 40)

    print(f"Order ID      : {order.get('orderId')}")
    print(f"Symbol        : {order.get('symbol')}")
    print(f"Type          : {order.get('type')}")
    print(f"Side          : {order.get('side')}")
    print(f"Status        : {order.get('status')}")
    print(f"Executed Qty  : {order.get('executedQty')}")
    print(f"Price         : {order.get('price')}")
    print(f"Average Price : {order.get('avgPrice', 'N/A')}")


if __name__ == "__main__":
    main()