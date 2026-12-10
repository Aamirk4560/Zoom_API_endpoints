"""Delete a Zoom meeting with the Zoom REST API (DELETE /meetings/{meetingId})."""
import os
import sys

import requests

ACCESS_TOKEN = os.environ.get("ZOOM_ACCESS_TOKEN", "")


def delete_zoom_meeting(meeting_id):
    """Delete the meeting and return True on success."""
    url = f"https://api.zoom.us/v2/meetings/{meeting_id}"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

    response = requests.delete(url, headers=headers, timeout=30)
    if response.status_code == 204:
        print("Meeting deleted successfully!")
        return True

    print(f"Failed to delete meeting. Status code: {response.status_code}")
    print("Error:", response.text)
    return False


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Usage: python "Zoom Delete Meeting.py" <meeting_id>')
    delete_zoom_meeting(sys.argv[1])
