# loadenv.py
import os

def load_env():
    return {
        "DB_ENV": os.environ.get("db_env"),
        "DB_HOST": os.environ.get("db_host"),
        "DB_USER": os.environ.get("db_user"),
        "DB_PASSWORD": os.environ.get("db_password"),
    }

def validate_env():
    required = ["db_env", "db_host", "db_user", "db_password"]
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        raise Exception(f"Missing environment variables: {missing}")
