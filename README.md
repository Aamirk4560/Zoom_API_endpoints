# 🔌 Zoom API Automation with Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-OAuth%20Callback-000000?logo=flask&logoColor=white)
![Zoom API](https://img.shields.io/badge/Zoom-REST%20API-2D8CFF?logo=zoom&logoColor=white)

Python scripts that automate Zoom meeting management through the **Zoom REST API**. The project covers the full **OAuth 2.0 authorization code flow** for getting an access token, plus scripts to **create** and **delete** meetings from code. These are the building blocks for scheduling bots, LMS integrations and reporting pipelines.

---

## ✨ Features

* **OAuth 2.0 sign-in** with a small Flask app that redirects to Zoom's consent screen and exchanges the authorization code for an access token.
* **Create meetings**, instant or scheduled, and print the meeting ID and join URL.
* **Delete meetings** by ID from the command line.
* **No secrets in code:** every credential is read from environment variables, and `.env` is git-ignored.

---

## 🧭 How It Works

```
Browser ──► Flask "/" ──► Zoom consent screen
                              │ (user approves)
Zoom ──► Flask "/callback?code=..." ──► POST /oauth/token ──► access token
                                                                │
          Zoom Create Meeting.py ──► POST   /v2/users/me/meetings
          Zoom Delete Meeting.py ──► DELETE /v2/meetings/{id}
```

---

## 🚀 Getting Started

1. **Create a Zoom OAuth app** in the [Zoom App Marketplace](https://marketplace.zoom.us/) and set its redirect URL to `http://localhost:8000/callback`. Add the `meeting:write` scope.
2. **Install dependencies**
   ```bash
   git clone https://github.com/Aamirk4560/Zoom_API_endpoints.git
   cd Zoom_API_endpoints
   pip install -r requirements.txt
   ```
3. **Configure credentials.** Copy `.env.example` and export the values in your shell:
   ```bash
   export ZOOM_CLIENT_ID=...
   export ZOOM_CLIENT_SECRET=...
   export ZOOM_REDIRECT_URI=http://localhost:8000/callback
   ```
4. **Get an access token**
   ```bash
   python "Zoom Access Token.py"
   # open http://localhost:8000, approve, then copy the token shown
   export ZOOM_ACCESS_TOKEN=...
   ```
5. **Create or delete meetings**
   ```bash
   python "Zoom Create Meeting.py"
   python "Zoom Delete Meeting.py" <meeting_id>
   ```

---

## 🗂️ Project Structure

| File | Purpose |
|---|---|
| `Zoom Access Token.py` | Flask app for the OAuth 2.0 authorization code flow |
| `Zoom Create Meeting.py` | Creates a meeting with `POST /users/me/meetings` |
| `Zoom Delete Meeting.py` | Deletes a meeting with `DELETE /meetings/{meetingId}` |
| `.env.example` | Template of the required environment variables |
| `requirements.txt` | Python dependencies |

---

## 🛠️ Tech Stack

Python · Flask · Requests · REST APIs · OAuth 2.0

---

## 🔭 Next Steps

* Refresh tokens automatically with the `refresh_token` grant.
* Add list and update endpoints, and schedule meetings with start time and duration.
* Export meeting and participant reports into a database for analytics.

---

## 👨‍💻 Author

**Aamir Ali**, Data Analyst & Data Engineer
[GitHub](https://github.com/Aamirk4560) · [LinkedIn](https://www.linkedin.com/in/aamir-ali-4275a21a3/)
