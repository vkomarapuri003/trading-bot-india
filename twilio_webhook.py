# twilio_webhook.py - Flask app to receive WhatsApp replies (Twilio webhook)
from flask import Flask, request
import os
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# Simple webhook: Twilio will POST incoming messages here
# You must configure this URL in Twilio console for your WhatsApp number

@app.route('/twilio_webhook', methods=['POST'])
def twilio_webhook():
    from_number = request.form.get('From')
    body = request.form.get('Body')
    # store or forward this reply to your order manager (DB, queue, etc.)
    print('Incoming WhatsApp from', from_number, '->', body)
    resp = MessagingResponse()
    resp.message('Received: ' + body)
    return str(resp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
