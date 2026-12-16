# YT2PAM — Installation guide

This document describes how to install and configure YT2PAM on Windows, Linux and macOS.

## 1. System requirements

- Python 3.12 or later (recommended)
- FFmpeg
- Internet access
- Access to a compatible PAM server
- A valid PAM API token

(Deno is recommended but not mandatory for all YouTube downloads.)

## 2. Windows

### Install system dependencies

Open PowerShell and run:

```powershell
winget install Python.Python.3.12
winget install Git.Git
winget install Gyan.FFmpeg
```

Optionally, install Deno:

```powershell
winget install DenoLand.Deno
```

Restart PowerShell after installation.

### Verify installation

```powershell
python --version
git --version
ffmpeg -version
```

### Clone the repository

```powershell
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

### Create and activate the virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Python dependencies

```powershell
python -m pip install -r requirements.txt
```

### Define the PAM token

```powershell
$env:PAM_TOKEN = "YOUR_TOKEN"
```

## 3. Linux (Debian / Ubuntu)

### Install system dependencies

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git ffmpeg
```

### Verify installation

```bash
python3 --version
git --version
ffmpeg -version
```

### Clone the repository

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

### Create and activate the virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### Define the PAM token

```bash
export PAM_TOKEN="YOUR_TOKEN"
```

## 4. macOS

The following instructions require [Homebrew](https://brew.sh/).

### Install system dependencies

```bash
brew install python git ffmpeg
```

Optionally, install Deno:

```bash
brew install deno
```

### Verify installation

```bash
python3 --version
git --version
ffmpeg -version
```

### Clone the repository

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

### Create and activate the virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### Define the PAM token

```bash
export PAM_TOKEN="YOUR_TOKEN"
```

## 5. Application configuration

Before starting YT2PAM, edit `config_files/config.json`.

```json
{
    "pam": {
        "url": "https://pam-ina.campus.colin.studio",
        "author": "Your Name"
    },
    "watcher": {
        "polling_interval": 60,
        "xml_directory": "drop_XML_here"
    },
    "youtube": {
        "max_duration": 600
    },
    "rss": {
        "channels": [],
        "videos_per_channel": 3
    }
}
```

Replace the PAM URL and author if necessary.

Add YouTube channel IDs to the `channels` list to enable RSS monitoring.

During testing, keep the polling interval at 60 seconds or more.

### Initialize the upload history

For a new installation, ensure that `config_files/uploaded_songs.json` exists and contains:

```json
{
    "songs": []
}
```

Do not reset this file after uploading videos, as it is used for persistent duplicate detection.

## 6. Start YT2PAM

Ensure that the virtual environment is activated and that the PAM token has been defined.

```bash
python main.py
```

The application automatically creates the required working directories.

Place an XML file in the configured monitoring directory to start processing a video.

Press `Ctrl+C` to stop the application.

The PAM token must be defined again when starting a new terminal session.

## 7. Development environment

To install the additional development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the following commands to check and format the source code:

```bash
ruff check .
ruff format .
ruff format --check .
```

## 8. Troubleshooting

### Python command not found

Verify that Python is installed and available in the system PATH.

### FFmpeg not found

Verify the installation using:

```bash
ffmpeg -version
```

### Missing PAM token

Ensure that the `PAM_TOKEN` environment variable is defined in the current terminal session.

Never store the token in a configuration file or commit it to Git.

### Invalid JSON configuration

Check the configuration file syntax:

```bash
python -m json.tool config_files/config.json
```

### YouTube JavaScript runtime warning

Some YouTube videos require a supported JavaScript runtime for reliable extraction.

Refer to the official documentation:

https://github.com/yt-dlp/yt-dlp/wiki/EJS

### SSL certificate verification errors

Corporate networks performing TLS inspection may cause certificate verification errors.

Use a properly configured certificate trust chain or test the application on another authorized network.

Disabling SSL certificate verification is not recommended.

### PAM connection errors

Verify the PAM server URL, network connectivity and server availability.

### Application logs

Detailed application logs are available in:

`logs/yt2pam.log`

## 9. Platform compatibility

| Operating system | Testing status |
|---|---|
| Windows | Development and functional testing performed |
| Linux | Installation procedure provided, not yet tested |
| macOS | Installation procedure provided, not yet tested |

A clean installation test is recommended before deploying the application in a new environment.
