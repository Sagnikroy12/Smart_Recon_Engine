import os
import shutil
import logging
from typing import Optional

logger = logging.getLogger(__name__)

def ensure_dir(directory: str) -> None:
    """Ensure that a directory exists."""
    if not os.path.exists(directory):
        os.makedirs(directory)
        logger.info(f"Created directory: {directory}")

def get_safe_path(directory: str, filename: str) -> str:
    """Join directory and filename safely."""
    return os.path.join(directory, filename)

def file_exists(filepath: str) -> bool:
    """Check if a file exists."""
    return os.path.isfile(filepath)

def get_extension(filepath: str) -> str:
    """Get the file extension in lowercase."""
    return os.path.splitext(filepath)[1].lower()

def is_excel_file(filepath: str) -> bool:
    """Check if the file is an Excel file."""
    return get_extension(filepath) in ['.xlsx', '.xls', '.xlsm']
