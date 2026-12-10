"""Create a Zoom meeting with the Zoom REST API (POST /users/me/meetings)."""
import os

import requests

ACCESS_TOKEN = os.environ.get("ZOOM_ACCESS_TOKEN", "")
API_URL = "https://api.zoom.us/v2/users/me/meetings"


def create_zoom_meeting(topic="Zoom meeting", meeting_type=1):
    """Create a meeting and return its details.

    meeting_type: 1 = instant meeting, 2 = scheduled meeting.
    """
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {"topic": topic, "type": meeting_type}

    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    if response.status_code == 201:
        meeting_info = response.json()
        print("Zoom meeting created successfully")
        print("Meeting ID:", meeting_info["id"])
        print("Join URL:", meeting_info["join_url"])
        return meeting_info

    print("Failed to create Zoom meeting.")
    print("Error:", response.text)
    return None


if __name__ == "__main__":
    create_zoom_meeting()
