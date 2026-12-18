"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok 2"


@app.route("/")
def index():
    waktu_server = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return f"""
    <html>
    <head>
        <title>FoodGo - Implementasi PaaS</title>
    </head>
    <body>
        <h1>FoodGo</h1>
        <h2>Implementasi Platform as a Service</h2>
        <p>Nama Kelompok: {NAMA_KELOMPOK}</p>
        <p>Waktu Server: {waktu_server}</p>
        <p>Aplikasi berhasil dijalankan!</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "application": "FoodGo",
        "timestamp": datetime.datetime.now().isoformat()
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)