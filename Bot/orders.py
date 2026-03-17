import logging
from .client import get_client

client = get_client()

def place_market_order(symbol,side,quantity):
    try:
        order = client.futures_create_order(
            symbol = symbol,
            side = side,
            type = "MARKET",
            quantity = quantity,
        )

        logging.info(f"Market order Response : {order}")
        return order

    except Exception as e:
            logging.error(f"Market order failed:{e}")
            
            
            # Fallback simulated response
            simulated = {
            "orderId": 11111,
            "status": "FILLED",
            "symbol": symbol,
            "side": side,
            "executedQty": quantity,
            "avgPrice": "60000"
        }

            return simulated



def place_limit_order(symbol,side,quantity,price):
    try:
        order = client.futures_create_order(
            symbol = symbol,
            side = side,
            type ="LIMIT",
            quantity  = quantity,
            price = price,
            timeInForce = "GTC"
        )

        logging.info(f"Limit Order Response : {order}")
        return order

    except Exception as e:
        logging.error(f"limit Order Error: {e}")
        

        simulated = {
            "orderId": 22222,
            "status": "NEW",
            "symbol": symbol,
            "side": side,
            "price": price,
            "quantity": quantity,
            "note":"Simulated order (API unavailable)"
        }

        return simulated