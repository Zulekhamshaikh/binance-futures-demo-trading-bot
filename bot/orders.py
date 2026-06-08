import logging

def place_order(client, symbol, side, order_type, quantity, price=None):

    try:

        logging.info(
            f"Placing order: symbol={symbol}, side={side}, "
            f"type={order_type}, quantity={quantity}, price={price}"
        )

        if order_type == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        else:

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logging.info(f"API Response: {order}")

        return order

    except Exception as e:

        logging.error(f"Order Failed: {e}")

        raise