
"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

KELOMPOK_11 = "KELOMPOK 11"


@app.route("/")
def index():
    # TODO 1: Menampilkan nama kelompok dan waktu server
    waktu_server = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return f"""
    <html>
        <head>
            <title>FoodGo - Kelompok 11</title>
        </head>
        <body>
            <h1>FoodGo</h1>
            <h2>{KELOMPOK_11}</h2>
            <p>Anggota Kelompok:</p>
            <ul>
                <li>FARREL ATHALLAH</li>
                <li>BRILIANT DAHSYAT ANUGRAH</li>
                <li>MISAEL FONATABA</li>
            </ul>
            <p>Waktu Server: {waktu_server}</p>
            <p>Status: Aplikasi Berjalan</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    # TODO 2: Mengembalikan JSON status kesehatan aplikasi
    return jsonify({
        "status": "ok",
        "application": "FoodGo",
        "kelompok": KELOMPOK_11,
        "timestamp": datetime.datetime.now().isoformat()
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
