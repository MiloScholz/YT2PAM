import logging
import colorlog

def logs():
        
    # Console handler configuration
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    console_handler.setFormatter(
        colorlog.ColoredFormatter(
            "%(log_color)s%(levelname)s%(reset)s | [%(message)s]",
            datefmt="%Y-%m-%d %H:%M:%S",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "fg_214",
                "ERROR": "red",
                "CRITICAL": "bold_red"
            }
        )
    )

    # Logs configuration
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s | %(levelname)s | %(module)s | [%(message)s]",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler("logs/yt2pam.log", encoding="utf-8"),
            console_handler
        ]
    )