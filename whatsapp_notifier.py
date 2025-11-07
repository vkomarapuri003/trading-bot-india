# whatsapp_notifier.py (Twilio template)
from twilio.rest import Client

class WhatsAppNotifier:
    def __init__(self, sid, token, from_number, to_number):
        self.client = Client(sid, token)
        self.from_number = from_number
        self.to_number = to_number

    def send_confirmation(self, text):
        msg = self.client.messages.create(from_=self.from_number, body=text, to=self.to_number)
        return msg.sid
