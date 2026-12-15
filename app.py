from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
  return "<h1>AdPilot</h1><p>AI Advertising Analytics Platform</p>"
