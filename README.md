# Surveillance Monitor

A Python application that automatically captures photos and screenshots, then uploads them to Dropbox for remote monitoring.

## Features

- Webcam photo capture using OpenCV
- Screen screenshot capture using PyAutoGUI
- Automatic Dropbox upload with file management
- Internet connectivity monitoring with retry logic
- Automatic cleanup of local files after successful upload
- Random filename generation for privacy and organization
- Continuous monitoring with configurable intervals

## Requirements

- Python 3.6+
- See [requirements.txt](requirements.txt) for full dependency list

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd screen
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure the Dropbox access token:
   - Update `TOKEN_FILE_URL` in `config.py` with your actual Dropbox token file URL
   - Replace the placeholder URL with your real token file location
   - The application will download the token file, extract the access token, and delete the temporary file

## Usage

Run the application:
```bash
python main.py
```

The application will:
- Continuously monitor internet connectivity
- When connected, download the Dropbox access token from the configured URL
- Capture a photo from the default webcam (camera 0)
- Take a screenshot of the entire screen
- Upload both files to Dropbox with random filenames
- Delete local files after successful upload
- Wait 5 minutes before the next capture cycle
- If internet is disconnected, retry every 60 seconds

## Configuration

### Dropbox Token

Update the `TOKEN_FILE_URL` constant in `config.py`:
```python
TOKEN_FILE_URL = "https://www.dropbox.com/scl/fi/YOUR_FILE_ID/data.txt?rlkey=YOUR_KEY&dl=1"
```

Replace `YOUR_FILE_ID` and `YOUR_KEY` with your actual Dropbox file details.

The token file should contain your Dropbox access token as plain text.

### Capture Intervals

You can adjust timing intervals in `config.py`:
- `CAPTURE_INTERVAL`: Photo/Screenshot capture interval (default: 300 seconds / 5 minutes)
- `RETRY_INTERVAL`: Internet retry interval when disconnected (default: 60 seconds)
- `DEFAULT_CAMERA_INDEX`: Camera device index (default: 0)

## How It Works

1. The application runs in an infinite loop
2. Checks for internet connectivity before proceeding
3. Downloads the Dropbox access token from the configured URL
4. Generates random 8-character filenames for photos and screenshots
5. Captures a photo from the webcam (if available)
6. Captures a screenshot of the screen
7. Uploads both files to Dropbox
8. Deletes local files after successful upload
9. Waits 5 minutes before repeating the process

## Project Structure

```
screen/
├── main.py              # Main entry point and application logic
├── config.py            # Configuration constants (URLs, intervals, settings)
├── capture.py           # Camera and screenshot capture functions
├── dropbox_client.py    # Dropbox API operations (upload, token management)
├── utils.py             # Utility functions (internet check, file operations)
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Git ignore rules
└── LICENSE             # MIT License
```

### Module Description

- **main.py**: Coordinates the overall workflow, imports and uses functions from other modules
- **config.py**: Centralized configuration settings (URLs, timing intervals, camera index)
- **capture.py**: Handles webcam photo capture and screen screenshot functionality
- **dropbox_client.py**: Manages Dropbox operations including token retrieval and file uploads
- **utils.py**: Contains helper functions for internet connectivity checks, random name generation, and file management

## Security Notes

- **Never commit your real Dropbox token URL to version control**
- The `config.py` file contains a placeholder URL - replace it with your actual token URL
- Ensure your webcam is available and accessible (default camera index 0)
- The application handles errors gracefully and continues running
- Files are automatically cleaned up after upload to save local storage
- Random filenames help maintain privacy and prevent naming conflicts

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.