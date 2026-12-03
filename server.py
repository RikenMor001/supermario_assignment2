import os
from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)
UPLOAD_DIR = os.path.join("static", "shots")
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.route("/")
def home():
    shots = sorted(os.listdir(UPLOAD_DIR), reverse=True)
    return render_template(
        "index.html",
        shots=shots[:12],
        total=len(shots),
        latest=shots[0] if shots else None,
        now=datetime.now().strftime("%H:%M:%S"),
    )


@app.route("/upload", methods=["POST"])
def upload():
    f = request.files.get("file")
    if not f:
        return {"ok": False}, 400
    name = f"shot_{datetime.now():%Y%m%d_%H%M%S}.jpg"
    f.save(os.path.join(UPLOAD_DIR, name))
    print(f"[+] received {name}")
    return {"ok": True, "file": name}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)