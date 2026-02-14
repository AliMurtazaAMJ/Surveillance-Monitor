"""
Configuration constants for the Surveillance Monitor application.
"""

# Dropbox token file URL - Replace with your actual token file URL
TOKEN_FILE_URL = "https://www.dropbox.com/scl/fi/YOUR_FILE_ID/data.txt?rlkey=YOUR_KEY&dl=1"

# Timing configurations (in seconds)
CAPTURE_INTERVAL = 300  # 5 minutes between captures
RETRY_INTERVAL = 60     # 1 minute retry interval when internet is down

# Camera settings
DEFAULT_CAMERA_INDEX = 0

# File naming
RANDOM_NAME_LENGTH = 8

