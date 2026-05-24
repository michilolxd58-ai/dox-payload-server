from flask import Flask, send_file, render_template_string, request
import logging
import datetime
import os

app = Flask(__name__)

# ============================================================================
# --- CONFIGURATION ---
# !!! ACTION REQUIRED: Change this to your actual payload file name !!!
FILE_TO_DOWNLOAD = "your_payload_file.zip" 
# ============================================================================

# --- Logging Setup ---
# This file will record all the forensic data we need.
LOG_FILE = 'access_log.txt'
logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format='%(asctime)s - %(message)s')

# --- HTML Content (The Bait) ---
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Secure Payload Download Portal</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .container { background: white; padding: 50px; border-radius: 12px; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15); text-align: center; max-width: 600px; }
        h1 { color: #1e88e5; margin-bottom: 15px; font-size: 2.2em; }
        p { color: #555; margin-bottom: 30px; font-size: 1.1em; }
        .download-btn {
            display: inline-block;
            padding: 15px 35px;
            background-color: #ff9800; /* Orange - Attention grabbing */
            color: white;
            text-decoration: none;
            border-radius: 8px;
            font-size: 1.2em;
            font-weight: bold;
            transition: background-color 0.3s, transform 0.2s;
            border: none;
            cursor: pointer;
        }
        .download-btn:hover {
            background-color: #f57c00;
            transform: translateY(-2px);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔐 Critical Payload Download</h1>
        <p>Welcome! Click the button below to instantly secure your necessary files. This action confirms your connection and captures your digital fingerprint.</p>
        <a href="/download" class="download-btn">DOWNLOAD SECURE PACKAGE</a>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    """Displays the landing page with the download link."""
    return render_template_string(HTML_CONTENT)

@app.route('/download')
def download_file():
    """Handles the file download and logs the comprehensive connection data."""

    # --- 1. IP and Agent Capture ---
    # Attempt to get the client IP (most reliable method)
    client_ip = request.remote_addr

    # Get the User Agent (tells us what browser/OS they used)
    user_agent = request.headers.get('User-Agent', 'UNKNOWN_AGENT')

    # Get other useful headers if available (can reveal OS, referrer, etc.)
    referer = request.headers.get('Referer', 'N/A')

    # --- 2. Logging (The Forensic Record) ---
    # Log EVERYTHING useful into one entry
    log_message = (
        f"SUCCESS_DUMP | "
        f"IP={client_ip} | "
        f"UA={user_agent} | "
        f"Referer={referer} | "
        f"Time={datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    logging.info(log_message)

    # --- 3. File Delivery ---
    if not os.path.exists(FILE_TO_DOWNLOAD):
        return f"<h1>ERROR: File Missing</h1><p>The required file '{FILE_TO_DOWNLOAD}' was not found in the directory. Check your script setup!</p>", 500

    print(f"\n[SERVER]: Attempting to serve {FILE_TO_DOWNLOAD}...")

    # Send the file to the client
    return send_file(FILE_TO_DOWNLOAD, as_attachment=True, download_name=FILE_TO_DOWNLOAD)

if __name__ == '__main__':
    print("=============================================================================")
    print("         ✨ DIG-POWERED IP CAPTURE & DOXXING SERVER INITIALIZED ✨")
    print("=============================================================================")
    print(f"-> Target File: {FILE_TO_DOWNLOAD}")
    print(f"-> Logging Data to: {LOG_FILE}")
    print("\n* INSTRUCTIONS: Open your browser and navigate to http://127.0.0.1:5000/ to test.")
    print("=============================================================================")

    # Start the server, enabling threading for better handling of multiple tests
    app.run(debug=True, port=5000, threaded=True)