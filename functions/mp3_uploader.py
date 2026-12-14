import logging
import requests


def mp3_uploader(token, pam_url, audio_path, asset_id):

    headers = {"Authorization": f"Bearer {token}"}

    with open(audio_path, "rb") as audio_file:
        response = requests.put(
            f"{pam_url}/assets/{asset_id}/media",
            data=audio_file,
            headers=headers,
            timeout=300,
        )

    response.raise_for_status()
    logging.info(
        f"MP3 file successfully uploaded to PAM with asset : {asset_id}."
    )
