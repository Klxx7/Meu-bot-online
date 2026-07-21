from flask import Flask
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot WhatsApp rodando 24h no Fly.io!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)