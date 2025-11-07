# kite_adapter.py
from kiteconnect import KiteConnect

class KiteAdapter:
    def __init__(self, api_key, api_secret, access_token=None):
        self.kite = KiteConnect(api_key=api_key)
        self.api_secret = api_secret
        if access_token:
            self.kite.set_access_token(access_token)

    def generate_login_url(self):
        return self.kite.login_url()

    def set_access_token(self, token):
        self.kite.set_access_token(token)

    def place_market_order(self, tradingsymbol, quantity=1, transaction_type='BUY'):
        try:
            order_id = self.kite.place_order(tradingsymbol=tradingsymbol, exchange='NSE',
                                             transaction_type=transaction_type, quantity=quantity,
                                             order_type='MARKET', product='MIS', variety='regular')
            return order_id
        except Exception as e:
            print('Order error', e)
            return None
