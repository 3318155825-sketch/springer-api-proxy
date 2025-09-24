from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# 分别为两个接口配置不同的 API Key
META_API_KEY = "453f6c9483cb75fd33b042e99f954f41"
OPEN_API_KEY = "1d17ba6fd79e870cb58d7c686e213a34"

# Springer Meta API
@app.route("/springer/meta", methods=["GET"])
def get_springer_meta():
    query = request.args.get("q", "dental implant")
    url = f"https://api.springernature.com/meta/v2/json?q=keyword:{query}&api_key={META_API_KEY}"
    res = requests.get(url)
    data = res.json()
    results = []

    for record in data.get("records", []):
        results.append({
            "title": record.get("title"),
            "doi": record.get("doi"),
            "abstract": record.get("abstract")
        })

    return jsonify(results)


# Springer Open Access API
@app.route("/springer/open", methods=["GET"])
def get_springer_open():
    query = request.args.get("q", "dental implant")
    url = f"https://api.springernature.com/openaccess/json?q=keyword:{query}&api_key={OPEN_API_KEY}"
    res = requests.get(url)
    data = res.json()
    results = []

    for record in data.get("records", []):
        results.append({
            "title": record.get("title"),
            "doi": record.get("doi"),
            "abstract": record.get("abstract")
        })

    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
