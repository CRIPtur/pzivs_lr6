"""Запуск Flask з публічним посиланням через pyngrok (локально або в Google Colab)."""
from pyngrok import ngrok

from app import create_app

app = create_app()

tunnel = ngrok.connect(5000)
print("Публічне посилання:", tunnel.public_url)

app.run(port=5000, use_reloader=False)
