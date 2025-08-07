import MetaTrader5 as mt5
import keyboard
import time

# Connect to MetaTrader 5
if not mt5.initialize():
    print("MT5 initialization failed")
    mt5.shutdown()
    exit()

print("MT5 Initialized. Waiting for button press...")

# Define trade settings
symbol = "XAUUSD"
lot = 0.1
sl = 100  # stop loss in points
tp = 200  # take profit in points

def place_buy_order():
    if not mt5.symbol_select(symbol, True):
        print(f"Failed to select {symbol}")
        return

    price = mt5.symbol_info_tick(symbol).ask
    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": mt5.ORDER_TYPE_BUY,
        "price": price,
        "sl": price - sl * mt5.symbol_info(symbol).point,
        "tp": price + tp * mt5.symbol_info(symbol).point,
        "deviation": 10,
        "magic": 234000,
        "comment": "USBButton Buy Order",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)
    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print("Trade failed:", result.retcode)
    else:
        print("Buy order placed!")

# Main loop
try:
    while True:
        if keyboard.is_pressed('b'):
            print("Button pressed! Sending Buy order...")
            place_buy_order()
            time.sleep(1.5)  # prevent multiple triggers
except KeyboardInterrupt:
    print("Stopped by user")

mt5.shutdown()
