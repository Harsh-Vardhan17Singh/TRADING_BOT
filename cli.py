import argparse
from Bot.orders import place_market_order, place_limit_order
from Bot.validators import validate_side, validate_order_type
from Bot.logging_config import setup_logging

parser = argparse.ArgumentParser()

parser.add_argument("--symbol",required= True)
parser.add_argument("--side",required =True)
parser.add_argument("--type",required = True)
parser.add_argument("--quantity",required = True , type = float)
parser.add_argument("--price",type = float)

args = parser.parse_args()

# If no arguments -->>  Interactive Mode

if not  args.symbol:
    print("Entering Interactive mode.....\n")

    args.symbol = input("Enter symbol (e.g, BTCUSDT):")
    args.side  = input("Enter side (BUY/SELL):")
    args.type = input("Enter Order type (MARKET/LIMIT):")
    args.quantity = float(input("Enter Quantity:"))


    if args.type == "LIMIT":
        args.price  = float(input("Enter Price:"))

# Validations

validate_side(args.side)
validate_order_type(args.type)

print("Order Request Summary")
print("Symbol:",args.symbol)
print("Side:",args.side)
print("Type:",args.type)
print("Quantity:",args.quantity)

try:
    if args.type == "MARKET":
        response = place_market_order(args.symbol,args.side,args.quantity)
    elif args.type == "LIMIT":
        if not args.price:
            raise ValueError("Price Required For LIMIT Order")
        
        response = place_limit_order(args.symbol,args.side,args.quantity,args.price)

    print("\nOrder Response:")
    print("Order ID:",response.get("orderId"))
    print("Status:",response.get("status"))
    print("Symbol:",response.get("symbol"))
    print("Side:",response.get("side"))
    print("Executed Qty:",response.get("executedQty",response.get("quantity")))
    print("Avg Price:",response.get("avgPrice",response.get("price","N/A")))

except Exception as e:
    print("Order Failed:",e)
