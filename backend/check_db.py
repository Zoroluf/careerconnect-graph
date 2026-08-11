import os

from dotenv import load_dotenv

from db import get_driver

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


if __name__ == "__main__":
    try:
        driver = get_driver()
        print("Connected to CognoDB successfully")
        driver.close()
    except Exception as exc:
        print(f"Connection failed: {exc}")
        raise
