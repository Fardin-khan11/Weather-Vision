import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "weathervision.db")

for d in [ASSETS_DIR, LOGS_DIR, DATA_DIR]:
    os.makedirs(d, exist_ok=True)
