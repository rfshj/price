import json
import random
import requests
from flask import Flask, render_template, redirect

app = Flask(__name__)

BOOST_LINK = "https://discord.com/channels/1416569311983833151/boosts"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/boost")
def boost():
    return redirect(BOOST_LINK)

# Vercel handler
def handler(request, response):
    return app(request.environ, response.start_response)
