from flask import Flask
from threading import Thread

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot online e operacional.", 200

def run():
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False,
        use_reloader=False
    )

def keep_alive():
    thread = Thread(target=run)
    thread.daemon = True
    thread.start()
