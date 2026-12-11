import json
import logging
import sys


def json_config():

    try :
        with open(r"config_files/pam_parameters.json", "r") as file:
            pam_parameters = json.load(file)
            pam_url = pam_parameters["pam"]["url"]
            pam_name = pam_parameters["pam"]["author"]    
    except json.JSONDecodeError as e:
        logging.critical(f"Invalid JSON file : {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        logging.critical(f"PAM configuration file not found : {e}")
        sys.exit(1)
    except KeyError as e:
        logging.critical(f"Missing parameter in PAM configuration : {e}")
        sys.exit(1)

    return pam_url, pam_name