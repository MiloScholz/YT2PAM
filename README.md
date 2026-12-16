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

## Prerequisites

- Python 3
- pip
- FFmpeg, available in the system PATH
- Internet connection
- Access to a compatible PAM instance
- A valid PAM API token

Deno is recommended for reliable YouTube extraction.
The Python dependencies include yt-dlp's JavaScript
runtime support.

## Installation

Clone the repository:

```bash
git clone https://github.com/MiloScholz/YT2PAM.git
cd YT2PAM
```

Create a virtual environment:

```bash
python -m venv .venv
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
pip install -r requirements.txt
```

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
| `url` | PAM server URL |
| `author` | Author associated with created assets |
| `polling_interval` | Monitoring interval in seconds |
| `xml_directory` | Directory monitored for XML files |
| `max_duration` | Maximum accepted video duration in seconds |
| `channels` | List of YouTube channel IDs to monitor |
| `videos_per_channel` | Number of recent videos retrieved per channel |

To disable RSS monitoring, leave the `channels` list empty.

During testing, the polling interval must be at least 60 seconds to avoid overloading external services.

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

The token must never be stored in the source code, configuration files or Git repository.

### Upload history

The `config_files/uploaded_songs.json` file stores previously uploaded videos.

For a new installation, its initial content must be:

```json
{
    "songs": []
}
```

This file must be preserved between application restarts to prevent duplicate uploads.

## Usage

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
├── JOURNAL.md
├── main.py
├── README.md
├── INSTALL.md
├── requirements-dev.txt
├── requirements.txt
└── ruff.toml
```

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

The log file is located at `logs/yt2pam.log`.

## Development

Install the development dependencies:

```bash
pip install -r requirements-dev.txt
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

The Ruff configuration defines a maximum line length of 79 characters.

## Known limitations

- YouTube extraction depends on the availability and compatibility of yt-dlp.
- Some YouTube videos may require a supported JavaScript runtime.
- Corporate proxies performing TLS inspection may cause certificate verification errors.
- Duplicate detection is based on the locally stored video URI.
- Rejected or unsuccessfully processed RSS videos may be checked again during subsequent monitoring cycles.
- The application processes videos sequentially.
- If media upload fails after asset creation, an incomplete asset may remain in the PAM.
- Linux and macOS installation procedures have not yet been validated.

## Use of artificial intelligence

### Scope of AI assistance

ChatGPT was used throughout the development of YT2PAM as a learning, debugging and documentation assistant.

The initial implementation of the core application was developed independently. AI assistance was mainly used to understand Python concepts, analyse exceptions, troubleshoot errors and review implementation choices.

The RSS monitoring feature was the main exception, for which AI was directly involved in code generation and integration into the main application.

### Relevant AI suggestions

One useful suggestion was to use a `finally` block to delete temporary MP3 files, including when an error occurs during PAM processing.

The application was tested to verify that temporary audio files were correctly deleted after successful ingestion.

AI was also used to generate XML test files covering malformed documents, missing tags, empty values and invalid YouTube video identifiers.

### Critical assessment of AI suggestions

Not all AI suggestions were accepted.

For example, AI suggested introducing a separate function to handle the common processing workflow for XML and RSS videos. I decided to keep this workflow within the main function because I preferred having a direct and centralised view of the application logic.

AI also suggested using `pathlib`, type annotations and docstrings. I deliberately retained my existing approach, favouring explicit function names and targeted comments. I acknowledge that this decision does not fully comply with the code quality requirements of the assessment.

AI-generated code was reviewed and tested rather than assumed to be correct.

### Independent development

Before integrating RSS monitoring, I independently developed the initial implementation of the core application, including XML monitoring, metadata extraction, duplicate detection, duration verification, audio downloading and PAM communication.

My objective was to develop my Python programming skills and understand the different components of the application rather than simply obtain a functional program through AI-generated code.

### Conclusion

Artificial intelligence helped accelerate troubleshooting, testing, documentation and RSS integration. However, implementation choices and functional validation remained my responsibility.

## Author

Milo Scholz

Digital Audiovisual Systems — INA Campus / Université Gustave Eiffel
