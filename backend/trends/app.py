from flask import Flask, jsonify, request
import random, math
app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(ok=True)

@app.get("/trends/top")
def top_trends():
    tags = [f"#trend{i}" for i in range(1,6)]
    return jsonify(trends=[{"tag": t, "score": round(random.random(),3)} for t in tags])

@app.get("/trends/forecast")
def forecast():
    horizon = int(request.args.get("h", 12))
    series = [math.sin(i/3.0)+random.random()*0.1 for i in range(horizon)]
    return jsonify(points=[round(x,3) for x in series])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
