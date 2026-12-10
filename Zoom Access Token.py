"""Zoom OAuth 2.0 (authorization code flow) helper.

Run this small Flask app, open http://localhost:8000 in a browser, sign in to
Zoom and approve the app. The callback exchanges the authorization code for an
access token, which the meeting scripts read from the ZOOM_ACCESS_TOKEN
environment variable.

Credentials come from environment variables (see .env.example) so that no
secrets are committed to the repository.
"""
import base64
import os
from urllib.parse import urlencode

import requests
from flask import Flask, redirect, request

app = Flask(__name__)

CLIENT_ID = os.environ.get("ZOOM_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("ZOOM_CLIENT_SECRET", "")
REDIRECT_URI = os.environ.get("ZOOM_REDIRECT_URI", "http://localhost:8000/callback")

ZOOM_AUTH_URL = "https://zoom.us/oauth/authorize"
ZOOM_TOKEN_URL = "https://zoom.us/oauth/token"


@app.route("/")
def home():
    """Redirect the user to Zoom's consent screen."""
    params = {
        "client_id": CLIENT_ID,
        "response_type": "code",
        "redirect_uri": REDIRECT_URI,
    }
    return redirect(f"{ZOOM_AUTH_URL}?{urlencode(params)}")


@app.route("/callback")
def callback():
    """Exchange the authorization code for an access token."""
    code = request.args.get("code")
    if not code:
        return "Authorization code not found.", 400

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
    }
    basic = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode()).decode()
    headers = {"Authorization": f"Basic {basic}"}

    response = requests.post(ZOOM_TOKEN_URL, data=data, headers=headers, timeout=30)
    if response.status_code == 200:
        access_token = response.json().get("access_token")
        return f"Access Token: {access_token}"
    return f"Failed to get the access token: {response.text}", response.status_code


if __name__ == "__main__":
    app.run(port=8000)
