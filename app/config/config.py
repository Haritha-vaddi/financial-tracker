"""
Configuration Management

This module handles all application configuration.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", 
    "mysql+mysqlconnector://root:password@localhost:3306/finance_tracker")

# Server Configuration
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8000))
RELOAD = os.getenv("RELOAD", "True").lower() == "true"

# Environment
ENV = os.getenv("ENV", "development")
DEBUG = ENV == "development"

# API Configuration
API_TITLE = "Smart Finance Tracker API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "A backend system for managing financial records with analytics"

# Validation Rules
MIN_AMOUNT = 0.01
MAX_AMOUNT = 1000000000
VALID_RECORD_TYPES = ["income", "expense"]
VALID_USER_ROLES = ["admin", "analyst", "viewer"]

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

print(f"Configuration loaded: ENV={ENV}, DEBUG={DEBUG}")
