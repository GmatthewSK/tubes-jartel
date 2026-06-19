from flask import Flask, request
from flask_cors import CORS
import socket
import os
import time

app = Flask(__name__)
CORS(app)

SERVER_NAME = os.getenv("SERVER_NAME", "UNKNOWN-SERVER")
DELAY = float(os.getenv("DELAY", "0"))

@app.route("/")
def index():
    return f"""
    <h1>Simulasi Load Balancing</h1>
    <p>Request diterima oleh: <b>{SERVER_NAME}</b></p>
    <p>Hostname container: {socket.gethostname()}</p>
    <p>Delay: {DELAY} detik</p>
    """

@app.route("/api")
def api():
    return f"Load Balancing | {SERVER_NAME} | hostname={socket.gethostname()} | client={request.remote_addr}\n"

@app.route("/slow")
def slow():
    time.sleep(DELAY)
    return f"Slow Response | {SERVER_NAME} | delay={DELAY} detik\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)