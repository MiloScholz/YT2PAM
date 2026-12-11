import requests
import logging

def asset_maker(token, pam_url, pam_name, song_details):

    headers = {"Authorization": f"Bearer {token}"}
    
    asset = {
        "title": song_details["title"],
        "author": pam_name,
        "body": song_details["description"],
    }
    
    response = requests.post(
        f"{pam_url}/assets", json=asset, headers=headers, timeout=10
    )
    
    response.raise_for_status()
    asset_id = response.json()["id"]

    logging.info(f"Asset created successfully : {asset_id}.")

    return asset_id