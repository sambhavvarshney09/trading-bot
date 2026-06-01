from app.logger import logger

def place_order(client, symbol, side, order_type, quantity, price=None):

    try:
        logger.info(f"Creating order: {symbol} {side} {order_type}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        # LIMIT order
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"Order Success: {response}")

        return response

    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        print(f"Error: {e}")
        return None