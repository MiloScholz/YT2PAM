import requests
import logging


def pam_healthcheck(pam_url):
    try:
        response = requests.get(f"{pam_url}/health", timeout=10)

        if response.status_code == 200:
            logging.info("PAM is reachable.")
            return True
        else:
            logging.error(f"PAM returned HTTP {response.status_code}.")
            return False

    except requests.exceptions.Timeout:
        logging.error("PAM connection timed out.")
        return False

    except requests.exceptions.RequestException as e:
        logging.error(f"Unable to connect to the PAM: {e}")
        return False
