# telegram_notifier.py
from telegram import Bot, Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext
import threading

class TelegramNotifier:
    def __init__(self, token, chat_id):
        self.bot = Bot(token=token)
        self.chat_id = chat_id
        self.pending = {}
        self.responses = {}

    def send_confirmation(self, text, timeout=300):
        msg = self.bot.send_message(chat_id=self.chat_id, text=text)
        event = threading.Event()
        self.pending[msg.message_id] = event
        event.wait(timeout=timeout)
        resp = self.responses.pop(msg.message_id, None)
        self.pending.pop(msg.message_id, None)
        return str(resp).lower() in ['y','yes','true']

    def start_listener(self, token):
        updater = Updater(token=token, use_context=True)
        dp = updater.dispatcher
        def reply_handler(update: Update, context: CallbackContext):
            if update.message.reply_to_message:
                mid = update.message.reply_to_message.message_id
                text = update.message.text.strip().lower()
                self.responses[mid] = text
                if mid in self.pending:
                    self.pending[mid].set()
        dp.add_handler(MessageHandler(Filters.text & Filters.chat(chat_id=int(self.chat_id)), reply_handler))
        import threading as _thr
        t = _thr.Thread(target=updater.start_polling, daemon=True)
        t.start()
