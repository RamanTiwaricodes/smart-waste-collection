"""
Configuration module for the Smart Waste Collection & Management Portal.
Loads sensitive settings (secret key, MySQL credentials) from a .env file
so secrets are never hardcoded in source code.
"""

import os
import secrets
from dotenv import load_dotenv

# Base directory of the Flask project
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Load environment variables from .env file if it exists
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Config:
    """Application configuration class read by Flask."""

    # Flask Secret Key (used for session signing & CSRF protection)
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)

    # MySQL Database Credentials (from environment variables)
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "smart_waste_db")

    # Secure Cookie & Session Settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("FLASK_ENV") == "production"

    # CSRF Protection Settings (Flask-WTF)
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = 3600

    # File Upload Settings
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH_MB", "5")) * 1024 * 1024
    UPLOAD_FOLDER = os.path.join(BASE_DIR, os.getenv("UPLOAD_FOLDER", "static/uploads"))
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    # Pagination Defaults
    ITEMS_PER_PAGE = 8
