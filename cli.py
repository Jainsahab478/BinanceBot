import argparse
from bot.client import get_client
from bot.orders import place_order
import logging 
from bot.logs import *

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required = True)
parser.add_argument("--side", required = True, choices=["BUY","SELL"])
parser.add_argument("--type", required = True, choices =["MARKET","LIMIT"])
parser.add_argument("--quantity", type = float, required = True)
parser.add_argument("--price", type = float)


args = parser.parse_args()

try:
    client = get_client()
    
    print("/n Order Request: ")
    print(vars(args))
    
    order = place_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
        
    )
    
    if args.type == "LIMIT" and args.price is None:
        print("Error: Price is reuired when order type is LIMIT")
        exit()
    
    print("/n Order Success!")
    print({
        "orderID": order.get("orderID"),
        "status": order.get("status"),
        "executedQty": order.get("executedQty"),
        "avgPrice": order.get("avgPrice")
    })
    
except Exception as e:
    print("An Error Occured")
    print(str(e))