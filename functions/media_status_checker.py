import requests
import logging


def media_status_checker(pam_url, asset_id):
    response = requests.get(
        f"{pam_url}/assets/{asset_id}/media_status", timeout=10
    )

    response.raise_for_status()

    media_available = response.json()["available"]
    media_status = response.json()["status"]

    if media_available:
        logging.info("Media upload status verified, media is online.")
        return True
    else:
        logging.warning(
            f"Media isn't available on PAM, media status : {media_status}."
        )
        return False
