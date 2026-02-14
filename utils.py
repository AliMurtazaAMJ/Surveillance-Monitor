"""
Utility functions for the Surveillance Monitor application.
"""

import os
import random
import string
import requests


def generate_random_name(length=8):
    """
    Generate a random string for filenames.
    
    Args:
        length (int): Length of the random string (default: 8)
    
    Returns:
        str: Random alphanumeric string
    """
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))


def is_internet_connected():
    """
    Check if internet connection is available.
    
    Returns:
        bool: True if internet is connected, False otherwise
    """
    try:
        requests.get('https://www.google.com', timeout=5)
        return True
    except requests.ConnectionError:
        return False


def delete_local_file(file_path):
    """
    Delete a file from the local filesystem.
    
    Args:
        file_path (str): Path to the file to delete
    
    Returns:
        bool: True if file was deleted successfully, False otherwise
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
        return True
    except Exception:
        return False

