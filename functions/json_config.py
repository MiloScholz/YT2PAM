import json
import logging
import sys


def json_config():

    try:
        with open(r"config_files/config.json", "r") as file:
            config = json.load(file)
    except json.JSONDecodeError as e:
        logging.critical(f"Invalid JSON file : {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        logging.critical(f"PAM configuration file not found : {e}")
        sys.exit(1)

    return config
