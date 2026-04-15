import logging

def place_order(client, symbol, side, order_type, quantity, price = None):
    try:
        logging.info(f"placing order : {symbol}, {side}, {order_type}, {quantity}, {price}")
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol = symbol,
                side = side,
                type = "MARKET",
                quantity = quantity
            )
        
        elif order_type == "LIMIT":
            if not price:
                raise ValueError("Price is required for limit order!")
            
            order = client.futures_create_order(
                symbol = symbol,
                side = side,
                type = "LIMIT",
                quantity = quantity,
                price = price,
                timeInForce = "GTC"
            )
        
        logging.info(f"Order Response : {order}")
        return order
    except Exception as e:
        print(f"An Error Occured: {str(e)}")
        raise