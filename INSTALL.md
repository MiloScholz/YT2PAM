# YT2PAM — Installation guide

This document describes how to install and configure YT2PAM on Windows, Linux and macOS.

## 1. System requirements

- Python 3.12 or later (recommended)
- pip
- FFmpeg
- Internet access
- Access to a compatible PAM server
- A valid PAM API token

Optional dependencies:

- Git, for cloning and updating the repository.
- Deno, recommended for improved YouTube download compatibility.

If Git is not installed, the project can also be downloaded as a ZIP archive from the GitHub repository. Extract the archive and open a terminal in the project directory.

## 2. Windows

### Install system dependencies

Open PowerShell and run:

```powershell
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

Optionally, install Git:

```powershell
winget install Git.Git
```

Restart PowerShell after installation.

### Verify installation

```powershell
python --version
ffmpeg -version
```

If Git is installed:

```powershell
git --version
```

### Clone the repository

```powershell
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

Skip this step if the project was downloaded as a ZIP archive.

### Create and activate the virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Python dependencies

```powershell
python -m pip install -r requirements.txt
python -m pip check
```

### Define the PAM token

```powershell
$env:PAM_TOKEN = Read-Host "PAM token" -MaskInput
```

Paste your PAM token when prompted and press Enter.

The `-MaskInput` parameter requires PowerShell 7.2 or later.

For older PowerShell versions, use:

```powershell
$env:PAM_TOKEN = "YOUR_TOKEN"
```

## 3. Linux (Debian / Ubuntu)

### Install system dependencies

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv ffmpeg
```

Optionally, install Git:

```bash
sudo apt install git
```

### Verify installation

```bash
python3 --version
ffmpeg -version
```

If Git is installed:

```bash
git --version
```

### Clone the repository

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

Skip this step if the project was downloaded as a ZIP archive.

### Create and activate the virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### Define the PAM token

From a Bash terminal:

```bash
read -rsp "PAM token: " PAM_TOKEN
export PAM_TOKEN
echo
```

Paste your PAM token when prompted and press Enter.

The token is not displayed while typing.

## 4. macOS

The following instructions require [Homebrew](https://brew.sh/).

### Install system dependencies

```bash
brew install python ffmpeg
```

Optionally, install Git:

```bash
brew install git
```

### Verify installation

```bash
python3 --version
ffmpeg -version
```

If Git is installed:

```bash
git --version
```

### Clone the repository

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

Skip this step if the project was downloaded as a ZIP archive.

### Create and activate the virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### Define the PAM token

From the default Zsh terminal:

```zsh
read -s "PAM_TOKEN?PAM token: "
export PAM_TOKEN
echo
```

Paste your PAM token when prompted and press Enter.

If using Bash instead of Zsh, follow the Linux procedure.

## 5. Optional JavaScript runtime

Some YouTube videos require JavaScript challenge solving to retrieve certain video formats.

YT2PAM can operate without Deno, but some video downloads may fail or produce warnings.

For improved compatibility, install the optional Deno dependency from the activated virtual environment:

```bash
python -m pip install "yt-dlp[default,deno]==2026.12.6"
```

This command installs the additional JavaScript runtime dependency alongside yt-dlp.

Verify the installation:

```bash
deno --version
python -m pip show yt-dlp-ejs
python -m pip check
```

Deno is not included as a mandatory dependency in `requirements.txt`.

This installation method was successfully tested on Ubuntu 24.04 LTS.

For further information, refer to the official [yt-dlp JavaScript challenge documentation](https://github.com/yt-dlp/yt-dlp/wiki/EJS).

## 6. Application configuration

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

### Configuration parameters

| Parameter | Description |
|---|---|
| `pam.url` | PAM server URL |
| `pam.author` | Author associated with created assets |
| `watcher.polling_interval` | Delay between monitoring cycles, in seconds |
| `watcher.xml_directory` | Directory monitored for XML files |
| `youtube.max_duration` | Maximum accepted video duration, in seconds |
| `rss.channels` | List of YouTube channel IDs to monitor |
| `rss.videos_per_channel` | Number of recent videos checked per channel |

Replace the PAM URL and author if necessary.

Add YouTube channel IDs to the `channels` list to enable RSS monitoring.

An empty channel list disables RSS monitoring without affecting XML processing.

During testing, keep the polling interval at 60 seconds or more and limit the number of monitored videos to avoid unnecessary use of the shared PAM storage.

### Initialize the upload history

For a new installation, ensure that `config_files/uploaded_songs.json` exists and contains:

```json
{
    "songs": []
}
```

Do not reset this file after uploading videos, as it is used for persistent duplicate detection.

## 7. Start YT2PAM

Ensure that:

- The virtual environment is activated.
- Python dependencies are installed.
- FFmpeg is available.
- The PAM token has been defined.
- The configuration and upload history files are valid.

Start the application:

```bash
python main.py
```

The application automatically creates the required working directories.

Place an XML file in the configured monitoring directory to start processing a video.

If YouTube channels are configured, RSS feeds are also monitored automatically.

The application runs continuously until stopped.

Press `Ctrl+C` to stop the application.

When opening a new terminal session, reactivate the virtual environment and define the PAM token again before starting YT2PAM.

## 8. Development environment

Development dependencies are optional and are not required to run YT2PAM.

To install them:

```bash
python -m pip install -r requirements-dev.txt
```

Run the following command to check the source code:

```bash
ruff check .
```

To format the source code:

```bash
ruff format .
```

To verify formatting without modifying files:

```bash
ruff format --check .
```

Ruff is configured through the `ruff.toml` file located in the project directory.

## 9. Troubleshooting

### Python command not found

Verify that Python is installed and available in the system PATH.

On Linux and macOS, use `python3` before creating the virtual environment.

If the `python` command is unavailable after creating the virtual environment, ensure that the environment has been activated.

### Virtual environment activation fails on Windows

If PowerShell prevents the activation script from running, the execution policy may be responsible.

If permitted by your organization's security policy, temporarily allow locally created scripts in the current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Missing Python dependencies

Ensure that the virtual environment is activated and reinstall the required dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### FFmpeg not found

Verify the installation using:

```bash
ffmpeg -version
```

If FFmpeg was recently installed, restart the terminal to reload the system PATH.

### Missing PAM token

Ensure that the `PAM_TOKEN` environment variable is defined in the current terminal session.

Never store the token in the source code, configuration files or Git repository.

### Invalid JSON configuration

Check the configuration file syntax:

```bash
python -m json.tool config_files/config.json
```

The upload history syntax can also be checked:

```bash
python -m json.tool config_files/uploaded_songs.json
```

### YouTube JavaScript runtime warning

Some YouTube videos require a supported JavaScript runtime for reliable extraction.

Install the optional Deno dependency as described in Section 5.

Verify that both Deno and the JavaScript challenge solver are available:

```bash
deno --version
python -m pip show yt-dlp-ejs
```

To test yt-dlp independently of YT2PAM without downloading a video or uploading anything to the PAM:

```bash
python -m yt_dlp --simulate --verbose "YOUTUBE_URL"
```

Replace `YOUTUBE_URL` with a valid YouTube video URL.

### YouTube download errors

YouTube may temporarily reject download requests or require additional verification.

Installing Deno can improve compatibility but does not guarantee that every video can be downloaded.

Failed RSS downloads are retried during subsequent monitoring cycles while the corresponding videos remain among the monitored entries.

### SSL certificate verification errors

Corporate networks performing TLS inspection may cause certificate verification errors.

Use a properly configured certificate trust chain or test the application on another authorized network.

Disabling SSL certificate verification is not recommended.

### PAM connection errors

Verify the PAM server URL, network connectivity and server availability.

Ensure that the PAM token is valid if authentication errors occur.

### Application logs

Detailed application logs are available in:

`logs/yt2pam.log`

The console displays operational messages, warnings and errors, while the log file also contains DEBUG-level information for troubleshooting.

## 10. Platform compatibility

| Operating system | Testing status |
|---|---|
| Windows 11 | Development and functional testing performed |
| Ubuntu 24.04 LTS | Installation and functional testing performed |
| macOS | Installation procedure provided, not tested |

Both XML-based and RSS-based ingestion workflows were successfully tested on Windows and Ubuntu.

### Linux validation environment

| Component | Version |
|---|---|
| Operating system | Ubuntu 24.04.2 LTS |
| Python | 3.12.3 |
| Git | 2.43.0 |
| FFmpeg | 6.1.1 |
| yt-dlp | 2026.12.6 |
| Deno | 2.9.9 |
| yt-dlp-ejs | 0.9.0 |
| Ruff | 0.17.7 |

The Linux validation included:

- Repository cloning and virtual environment creation.
- Python dependency installation.
- Automatic working directory creation.
- XML-based ingestion.
- RSS-based ingestion.
- YouTube JavaScript challenge solving using Deno.
- PAM asset creation and MP3 upload.
- Media availability verification.
- Persistent duplicate detection after restarting the application.
- XML archiving.
- Temporary MP3 cleanup.
- Ruff linting and formatting checks.

All Ruff checks passed on both Windows and Ubuntu, with all 21 Python files correctly formatted.

The Linux validation was performed in an existing Ubuntu virtual machine using a newly cloned repository and a dedicated Python virtual environment.

A clean installation test is recommended before deploying the application in a new environment.