import json
import os
import time
from pathlib import Path

from flask import Flask, Response, jsonify, send_from_directory

app = Flask(__name__, static_folder=".")

DATA_DIR = os.environ.get("DATA_DIR", "/app/data")
DATA_FILE = os.path.join(DATA_DIR, "word_counts.json")
SSE_POLL_INTERVAL = float(os.environ.get("SSE_POLL_INTERVAL", "3"))


def read_word_counts() -> dict:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/data")
def data():
    counts = read_word_counts()
    return jsonify(counts)


@app.route("/stream")
def stream():
    def event_generator():
        last_content = None
        while True:
            try:
                counts = read_word_counts()
                content = json.dumps(counts)
                if content != last_content:
                    last_content = content
                    yield f"data: {content}\n\n"
            except Exception as e:
                yield f"data: {{}}\n\n"
            time.sleep(SSE_POLL_INTERVAL)

    return Response(
        event_generator(),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, threaded=True)
