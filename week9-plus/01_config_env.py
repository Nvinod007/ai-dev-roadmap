"""
Week 9+ — 01: Dev vs prod config from env
Run: python week9-plus/01_config_env.py
"""

import os

from dotenv import load_dotenv

load_dotenv()

APP_ENV = os.getenv("APP_ENV", "development")
DEBUG = APP_ENV == "development"

print("APP_ENV:", APP_ENV)
print("DEBUG:", DEBUG)
print("In production you set APP_ENV=production on the server (no .env file).")
