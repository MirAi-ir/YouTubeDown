import os


APP_NAME = "YouTube Down"

VERSION = "2.0.0"
FFMPEG_PATH = r"C:\ffmpeg\bin"

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


DOWNLOAD_DIR = os.path.join(
    BASE_DIR,
    "downloads"
)


CONFIG_DIR = os.path.join(
    BASE_DIR,
    "config"
)


COOKIE_FILE = os.path.join(
    CONFIG_DIR,
    "cookies.txt"
)


os.makedirs(
    DOWNLOAD_DIR,
    exist_ok=True
)


os.makedirs(
    CONFIG_DIR,
    exist_ok=True
)