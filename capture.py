"""
Capture functions for webcam photos and screenshots.
"""

import cv2
import pyautogui

def capture_photo(filename="photo.jpg", camera_index=0):
    """
    Capture a photo using the webcam.
    
    Args:
        filename (str): Name of the file to save the photo as
        camera_index (int): Index of the camera to use (default: 0)
    
    Returns:
        bool: True if photo was captured successfully, False otherwise
    """
    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        return False

    ret, frame = cap.read()  # Capture a frame
    if ret:
        cv2.imwrite(filename, frame)  # Save the captured frame as an image
        cap.release()  # Release the camera
        return True
    else:
        cap.release()  # Release the camera
        return False


def take_screenshot(filename="screenshot.png"):
    """
    Take a screenshot of the entire screen.
    
    Args:
        filename (str): Name of the file to save the screenshot as
    
    Returns:
        bool: True if screenshot was taken successfully, False otherwise
    """
    try:
        screenshot = pyautogui.screenshot()  # Capture the screen
        screenshot.save(filename)  # Save the screenshot
        return True
    except Exception:
        return False