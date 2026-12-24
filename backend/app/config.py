import os

APP_VERSION = "0.1.0"
CONTRACT_VERSION = "0.1.0"

APP_ENV = os.getenv("APP_ENV", "dev")
DATA_MODE = os.getenv("DATA_MODE", "mock")
GIT_SHA = os.getenv("GIT_SHA", "dev")
SNAPSHOT_ID = os.getenv("SNAPSHOT_ID", "none")
MODEL_VERSION = os.getenv("MODEL_VERSION", "none")
