# trade_manager.py
from connectors.kite_adapter import KiteAdapter
from notifier.telegram_notifier import TelegramNotifier
from notifier.whatsapp_notifier import WhatsAppNotifier
import config

kite = KiteAdapter(config.ZERODHA_API_KEY, config.ZERODHA_API_SECRET, access_token=config.ZERODHA_ACCESS_TOKEN)
telegram = TelegramNotifier(config.TELEGRAM_BOT_TOKEN, config.TELEGRAM_CHAT_ID)

def confirm_and_place(symbol, qty, price, stop, take):
    text = f"Trade signal: BUY {symbol} at {price:.2f}\nStop: {stop:.2f}\nTarget: {take:.2f}\nReply to this message with 'yes' to execute."
    ok = telegram.send_confirmation(text)
    if ok:
        order_id = kite.place_market_order(symbol, quantity=qty, transaction_type='BUY')
        return order_id
    return None
