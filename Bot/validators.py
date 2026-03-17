def validate_side(side):
    if side not in ["BUY","SELL"]:
        raise ValueError(f"f Invalid Side : {side} , Side Must be BUY or SELL ")

def validate_order_type(order_type):
    if order_type not in ["MARKET","LIMIT"]:
        raise ValueError("Order Type must be MARKET or LIMIT")
        
