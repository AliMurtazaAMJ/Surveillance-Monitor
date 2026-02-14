"""
Dropbox client operations for file uploads and token management.
"""

import os
import requests
import dropbox
from dropbox.exceptions import ApiError


def get_access_token(token_file_url):
    """
    Download the token file and extract the access token.
    
    Args:
        token_file_url (str): URL to download the token file from
    
    Returns:
        str: Access token if successful, None otherwise
    """
    try:
        # Download the file
        response = requests.get(token_file_url)
        response.raise_for_status()  # Raise an error for bad status codes

        # Save the file temporarily
        temp_file = "data.txt"
        with open(temp_file, "wb") as f:
            f.write(response.content)

        # Read the token from the file
        with open(temp_file, "r") as f:
            token = f.read().strip()

        # Delete the temporary file
        os.remove(temp_file)

        return token
    except Exception:
        return None


def upload_file_to_dropbox(file_path, file_name, access_token):
    """
    Upload a file to Dropbox.
    
    Args:
        file_path (str): Local path to the file to upload
        file_name (str): Name to use for the file in Dropbox
        access_token (str): Dropbox access token
    
    Returns:
        bool: True if upload was successful, False otherwise
    """
    try:
        dbx = dropbox.Dropbox(access_token)
        with open(file_path, 'rb') as f:
            dbx.files_upload(
                f.read(),
                f'/{file_name}',
                mode=dropbox.files.WriteMode.overwrite
            )
        return True
    except ApiError:
        return False
    except Exception:
        return False

