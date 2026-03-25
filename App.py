from flask import Flask, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>☁️ SKY BEAN</h1>
    <form action="/search">
        <input name="q" placeholder="Search...">
        <button>Go</button>
    </form>
    """

@app.route("/search")
def search():
    q = request.args.get("q")
    url = "https://duckduckgo.com/html/?q=" + q
    r = requests.get(url)
    return r.text

app.run(host="0.0.0.0", port=10000)
