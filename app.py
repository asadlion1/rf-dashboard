# app.py
from flask import Flask, render_template, jsonify
from models import db
from drivers.mock_rf import MockRF

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///rf.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

# Flask 3.x: do one-time setup inside an app context
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sweep")
def sweep():
    drv = MockRF(); drv.connect()
    freqs = [2.30e9 + i*5e6 for i in range(0, 61)]  # 2.30 → 2.60 GHz
    data = []
    for f in freqs:
        drv.set_frequency(f)
        m = drv.measure()
        data.append({"freq": f, **m})
    return jsonify({"measurements": data})

if __name__ == "__main__":
    app.run(debug=True)
