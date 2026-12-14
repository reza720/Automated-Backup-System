import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

env = {
    "db":{
        "name": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT")),
        "password": os.getenv("DB_PASSWORD")
    },
    "source_storage":{
        "endpoint": os.getenv("SOURCE_STORAGE_ENDPOINT"),
        "access_key": os.getenv("SOURCE_STORAGE_ACCESS_KEY"),
        "secret_key": os.getenv("SOURCE_SECRET_KEY"),
        "bucket": os.getenv("SOURCE_STORAGE_BUCKET")
    },
    "backup_storage":{
        "endpoint": os.getenv("BACKUP_STORAGE_ENDPOINT"),
        "access_key": os.getenv("BACKUP_STORAGE_ACCESS_KEY"),
        "secret_key": os.getenv("BACKUP_STORAGE_SECRET_KEY"),
        "bucket": os.getenv("BACKUP_STORAGE_BUCKET")
    },
    "age":{
        "publci_key": os.getenv("AGE_PUBLIC_KEY"),
        "private_key_file": os.getenv("AGE_PRIVATE_KEY_FILE")
    }
}

