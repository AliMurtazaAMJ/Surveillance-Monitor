"""
Main entry point for the Surveillance Monitor application.
"""

import time
from config import (
    TOKEN_FILE_URL,
    CAPTURE_INTERVAL,
    RETRY_INTERVAL,
    DEFAULT_CAMERA_INDEX,
    RANDOM_NAME_LENGTH
)
from utils import (
    generate_random_name,
    is_internet_connected,
    delete_local_file
)
from capture import capture_photo, take_screenshot
from dropbox_client import get_access_token, upload_file_to_dropbox


def main():
    """
    Main function to execute the surveillance monitoring process.
    """
    while True:
        if is_internet_connected():
            # Get the access token from the Dropbox file
            access_token = get_access_token(TOKEN_FILE_URL)
            if not access_token:
                time.sleep(RETRY_INTERVAL)
                continue

            # Generate random names for the files
            photo_name = f"photo_{generate_random_name(RANDOM_NAME_LENGTH)}.jpg"
            screenshot_name = f"screenshot_{generate_random_name(RANDOM_NAME_LENGTH)}.png"

            # Capture a photo
            if capture_photo(photo_name, DEFAULT_CAMERA_INDEX):
                # Upload the photo to Dropbox
                if upload_file_to_dropbox(photo_name, photo_name, access_token):
                    # Delete the photo from local storage after successful upload
                    delete_local_file(photo_name)

            # Take a screenshot
            if take_screenshot(screenshot_name):
                # Upload the screenshot to Dropbox
                if upload_file_to_dropbox(screenshot_name, screenshot_name, access_token):
                    # Delete the screenshot from local storage after successful upload
                    delete_local_file(screenshot_name)

            # Wait for the configured interval before next capture
            time.sleep(CAPTURE_INTERVAL)
        else:
            time.sleep(RETRY_INTERVAL)  # Wait before retrying when internet is down


if __name__ == "__main__":
    main()
