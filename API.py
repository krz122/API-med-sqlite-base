
from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

def hent_elever():
    conn = sqlite3.connect("ElevData.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM elever")

    elever = cursor.fetchall()
    conn.close()

    return [dict(elev) for elev in elever]


@app.route("/elever", methods=["GET"])
def vis_elever():
    elever = hent_elever()
    return jsonify(elever)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
