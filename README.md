# YT2PAM — YouTube to Production Asset Management

## Overview

YT2PAM is a Python application designed to automate the ingestion of YouTube audio content into a Production Asset Management (PAM) system.

This project was developed as part of the Digital Audiovisual Systems (SAN) degree at INA Campus and Université Gustave Eiffel.

## Features

- Continuous XML directory monitoring.
- Automatic extraction of video metadata from XML files.
- YouTube channel monitoring through RSS feeds.
- Video duration verification.
- Automatic audio downloading and MP3 conversion.
- PAM asset creation and media upload through a REST API.
- Media availability verification.
- Persistent duplicate detection using a JSON history file.
- Automatic temporary MP3 file deletion.
- XML file archiving according to processing status.
- JSON-based configuration.
- Secure PAM token management through an environment variable.
- Console and file logging.
- Error handling and continuous operation.
- Windows and Linux compatibility.

## Prerequisites

- Python 3.12 or later (recommended)
- pip
- FFmpeg, available in the system PATH
- Internet connection
- Access to a compatible PAM instance
- A valid PAM API token

Git is optional and can be used to clone and update the repository.

Deno is optional but recommended for improved YouTube download compatibility.

## Installation

Clone the repository:

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

Alternatively, download and extract the ZIP archive from GitHub.

Create a virtual environment on Windows:

```powershell
python -m venv .venv
```

On Linux or macOS:

```bash
python3 -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### Optional JavaScript runtime

Some YouTube videos require JavaScript challenge solving.

For improved compatibility, install the optional Deno dependency from the activated virtual environment:

```bash
python -m pip install "yt-dlp[default,deno]==2026.12.6"
```

Deno is not included as a mandatory dependency in `requirements.txt`.

For detailed operating system-specific installation instructions, refer to [INSTALL.md](INSTALL.md).

## Configuration

The application configuration is stored in `config_files/config.json`.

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

| Parameter | Description |
|---|---|
| `pam.url` | PAM server URL |
| `pam.author` | Author associated with created assets |
| `watcher.polling_interval` | Delay between monitoring cycles in seconds |
| `watcher.xml_directory` | Directory monitored for XML files |
| `youtube.max_duration` | Maximum accepted video duration in seconds |
| `rss.channels` | List of YouTube channel IDs to monitor |
| `rss.videos_per_channel` | Number of recent videos checked per channel |

Replace the PAM URL and author if necessary.

To enable RSS monitoring, add YouTube channel IDs to the `channels` list.

To disable RSS monitoring, leave the `channels` list empty.

During testing, the polling interval must be at least 60 seconds. Limit the number of monitored videos to avoid unnecessary use of shared PAM storage.

### PAM authentication

The PAM API token must be defined through the `PAM_TOKEN` environment variable.

Windows PowerShell:

```powershell
$env:PAM_TOKEN = "YOUR_TOKEN"
```

Linux and macOS:

```bash
export PAM_TOKEN="YOUR_TOKEN"
```

Replace `YOUR_TOKEN` with your actual PAM API token.

For methods that avoid displaying the token while entering it, refer to [INSTALL.md](INSTALL.md).

The token must never be stored in the source code, configuration files or Git repository.

The environment variable must be defined again when starting a new terminal session.

### Upload history

The `config_files/uploaded_songs.json` file stores previously uploaded videos.

For a new installation, its initial content must be:

```json
{
    "songs": []
}
```

This file must be preserved between application restarts to prevent duplicate uploads.

Only successfully uploaded and verified videos are added to the history.

## Usage

Ensure that the virtual environment is activated, the application is configured and the PAM token is defined.

Start the application:

```bash
python main.py
```

To ingest a YouTube video manually, place an XML file in the configured monitoring directory.

Example:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<song>
    <title>Example video</title>
    <description>Example description</description>
    <uri>https://www.youtube.com/watch?v=VIDEO_ID</uri>
</song>
```

Replace `VIDEO_ID` with a valid YouTube video identifier.

If RSS monitoring is enabled, recent videos from the configured YouTube channels are also automatically retrieved and processed.

The application runs continuously until stopped using `Ctrl+C`.

## Processing workflow

1. Monitor the XML directory and configured RSS feeds.
2. Extract video metadata.
3. Check whether the video has already been uploaded.
4. Verify the video duration.
5. Check PAM availability.
6. Download and convert the audio to MP3.
7. Create a PAM asset.
8. Upload the MP3 file.
9. Verify media availability.
10. Update the upload history.
11. Archive the XML file when applicable.
12. Delete the temporary MP3 file.

## Project structure

```text
YT2PAM/
├── config_files/
│   ├── config.json
│   └── uploaded_songs.json
├── drop_XML_here/
├── functions/
├── logs/
│   └── yt2pam.log
├── MP3_files_local/
├── samples/
│   ├── xml_troubleshooting_files/
│   └── song_description_sample.xml
├── xml_archive/
│   ├── discarded_xml/
│   ├── failed_xml/
│   └── uploaded_xml/
├── .gitignore
├── JOURNAL.md
├── main.py
├── README.md
├── INSTALL.md
├── requirements-dev.txt
├── requirements.txt
└── ruff.toml
```

Working directories are automatically created when the application starts.

Generated logs, temporary MP3 files, processed XML files, Python caches and virtual environments are excluded from Git tracking through `.gitignore`.

### Files read and written

| File or directory | Usage |
|---|---|
| `config_files/config.json` | Application configuration read at startup |
| `config_files/uploaded_songs.json` | Persistent upload history read and updated during operation |
| `drop_XML_here/` | Incoming XML files with the default configuration |
| `MP3_files_local/` | Temporary downloaded audio files |
| `xml_archive/` | Archived XML files |
| `logs/yt2pam.log` | Detailed application logs |

### XML archiving

| Directory | Purpose |
|---|---|
| `uploaded_xml` | Successfully processed XML files |
| `discarded_xml` | Duplicate videos or videos exceeding the duration limit |
| `failed_xml` | XML files that could not be processed successfully |

Archived XML filenames include a timestamp to prevent filename collisions.

## Logging and error handling

YT2PAM uses the Python `logging` and `colorlog` libraries.

- The console displays colour-coded messages at INFO level and above.
- The log file records messages at DEBUG level and above, including timestamps.
- Invalid XML files, unavailable videos, RSS retrieval failures and PAM connection errors are handled without intentionally stopping the monitoring process.
- Missing or invalid essential configuration prevents the application from starting or continuing safely.
- Temporary MP3 cleanup is handled through a `finally` block.

The log file is located at `logs/yt2pam.log`.

## Development

Development dependencies are optional and are not required to run the application.

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Check code quality:

```bash
ruff check .
```

Format the source code:

```bash
ruff format .
```

Verify formatting:

```bash
ruff format --check .
```

The Ruff configuration defines a maximum line length of 79 characters and enables the E4, E7, E9, F and E501 linting rules.

## Testing and platform compatibility

YT2PAM was developed and functionally tested on Windows 11. An additional deployment and validation procedure was performed on an Ubuntu 24.04 LTS virtual machine using a newly cloned repository and a dedicated Python virtual environment.

| Validation | Windows 11 | Ubuntu 24.04 LTS |
|---|---|---|
| Dependency installation | Passed | Passed |
| XML-based ingestion | Passed | Passed |
| RSS-based ingestion | Passed | Passed |
| Audio download and MP3 conversion | Passed | Passed |
| PAM asset creation and media upload | Passed | Passed |
| Media availability verification | Passed | Passed |
| Persistent duplicate detection | Passed | Passed |
| XML archiving | Passed | Passed |
| Temporary MP3 cleanup | Passed | Passed |
| Ruff linting | Passed | Passed |
| Ruff formatting | Passed | Passed |

All 21 Python files passed Ruff linting and formatting checks on both platforms.

Additional tests were performed on Windows to verify error handling, configurable monitoring parameters, multiple RSS channels and persistent RSS duplicate detection.

JavaScript challenge solving using Deno was successfully validated on Ubuntu.

macOS installation instructions are provided, but the application has not been tested on this platform.

Further information about the development process, implementation choices and functional tests is available in [JOURNAL.md](JOURNAL.md).

## Known limitations

- YouTube extraction depends on the availability and compatibility of yt-dlp.
- Some YouTube videos may require a supported JavaScript runtime.
- YouTube may temporarily reject download requests or require additional verification, even when Deno is installed.
- Corporate proxies performing TLS inspection may cause certificate verification errors.
- Duplicate detection is based on the locally stored video URI.
- Rejected or unsuccessfully processed RSS videos may be checked again during subsequent monitoring cycles.
- Failed RSS downloads are retried while the corresponding videos remain among the monitored entries.
- The application processes videos sequentially.
- If media upload fails after asset creation, an incomplete asset may remain in the PAM.
- macOS compatibility has not been functionally validated.

## Use of artificial intelligence

### Scope of AI assistance

ChatGPT was used as a learning, debugging, code review, testing and documentation assistant.

The initial implementation of the core application was developed independently. AI assistance was mainly used to understand Python concepts, analyse exceptions, improve code readability and review implementation choices.

RSS monitoring was the main exception, for which AI was directly involved in code generation and integration into the main application.

No AI coding agent or AI-assisted code generation tool integrated into the IDE, such as Codex, was used during development.

### Relevant AI suggestions

One useful suggestion was to use a `finally` block to delete temporary MP3 files, including when an error occurs during PAM processing.

Functional tests on Windows and Ubuntu confirmed that temporary audio files were correctly deleted after successful ingestion.

AI was also used to generate XML test files covering malformed documents, missing tags, empty values and invalid YouTube video identifiers.

### Critical assessment of AI suggestions

Not all AI suggestions were accepted.

For example, AI suggested introducing a separate function to handle the common processing workflow for XML and RSS videos. I decided to keep this workflow within the main function to maintain a direct and centralised view of the application logic.

AI also suggested using `pathlib`, type annotations and docstrings. I deliberately retained my existing approach, favouring explicit function names and targeted comments.

AI-generated code and suggestions were reviewed and tested rather than assumed to be correct.

### Independent development

Before integrating RSS monitoring, I independently developed the initial implementation of the core application, including XML monitoring, metadata extraction, duplicate detection, duration verification, audio downloading and PAM communication.

My objective was to develop my Python programming skills and understand the different components of the application rather than simply obtain a functional program through AI-generated code.

### Conclusion

Artificial intelligence helped accelerate troubleshooting, code review, testing, documentation and RSS integration. However, implementation choices and functional validation remained my responsibility.

## Author

Milo Scholz