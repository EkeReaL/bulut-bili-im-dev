import math
import os

import joblib
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.joblib")
model = joblib.load(MODEL_PATH)


def format_tl(value: float) -> str:
    return f"{round(value):,}".replace(",", ".") + " TL"


def parse_metrekare(raw_value: str) -> float:
    cleaned = str(raw_value).strip().replace(",", ".")
    if not cleaned:
        raise ValueError("Lütfen bir metrekare değeri girin.")
    value = float(cleaned)
    if not math.isfinite(value) or value <= 0 or value > 10000:
        raise ValueError("Lütfen 0 ile 10.000 arasında geçerli bir m² girin.")
    return value


@app.route("/", methods=["GET", "POST"])
def index():
    tahmin = None
    hata = None
    girilen = ""

    if request.method == "POST":
        girilen = request.form.get("metrekare", "")
        try:
            m2 = parse_metrekare(girilen)
            fiyat = float(model.predict([[m2]])[0])
            tahmin = {
                "m2": f"{m2:g}",
                "fiyat": format_tl(max(0.0, fiyat)),
            }
        except ValueError as err:
            hata = str(err) if "Lütfen" in str(err) else "Geçerli bir sayı girin."

    return render_template("index.html", tahmin=tahmin, hata=hata, girilen=girilen)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True) or {}
    try:
        m2 = parse_metrekare(data.get("metrekare", ""))
    except ValueError as err:
        return jsonify({"error": str(err)}), 400

    fiyat = max(0.0, float(model.predict([[m2]])[0]))
    return jsonify({"metrekare": m2, "tahmini_fiyat_tl": round(fiyat)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)