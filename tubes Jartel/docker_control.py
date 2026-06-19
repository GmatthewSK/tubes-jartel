from flask import Flask, jsonify
from flask_cors import CORS
import subprocess

app = Flask(__name__)
CORS(app)

@app.route("/stop/<container>")
def stop_container(container):
    subprocess.run(["docker", "stop", container])
    return jsonify({
        "status":"stopped",
        "container":container
    })

@app.route("/start/<container>")
def start_container(container):
    subprocess.run(["docker", "start", container])
    return jsonify({
        "status":"started",
        "container":container
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)