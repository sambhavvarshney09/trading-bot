from app.client import get_client
from app.trading import place_order
from app.utils import validate_side, validate_order_type

def main():

    print("\n===== Binance Futures Testnet Bot =====\n")

    symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()

    side = input("Enter Side (BUY/SELL): ").upper()

    if not validate_side(side):
        print("Invalid side!")
        return

    order_type = input("Enter Order Type (MARKET/LIMIT): ").upper()

    if not validate_order_type(order_type):
        print("Invalid order type!")
        return

    try:
        quantity = float(input("Enter Quantity: "))
    except:
        print("Invalid quantity!")
        return

    price = None

    if order_type == "LIMIT":
        try:
            price = float(input("Enter Price: "))
        except:
            print("Invalid price!")
            return

    print("\n===== ORDER SUMMARY =====")
    print(f"Symbol      : {symbol}")
    print(f"Side        : {side}")
    print(f"Order Type  : {order_type}")
    print(f"Quantity    : {quantity}")

    if price:
        print(f"Price       : {price}")

    client = get_client()

    response = place_order(
        client,
        symbol,
        side,
        order_type,
        quantity,
        price
    )

    print("\n===== RESPONSE =====")

    if response:
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Symbol        : {response.get('symbol')}")
        print("\nOrder placed successfully!")
    else:
        print("Failed to place order!")

if __name__ == "__main__":
    main()