from datetime import datetime
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def log(message):
    text = f"[{datetime.now().strftime('%H:%M:%S')}] {message}"
    print(text)

    with open(LOG_DIR / "server.log", "a", encoding="utf-8") as f:
        f.write(text + "\n")