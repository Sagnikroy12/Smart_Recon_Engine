import os
from datetime import datetime
from typing import List, Tuple

def validate_files_exist(file_paths: List[str]) -> Tuple[bool, str]:
    """Validate that all provided file paths exist."""
    for path in file_paths:
        if not path:
            continue # Allow optional files handled by service
        if not os.path.exists(path):
            return False, f"File not found: {path}"
    return True, ""

def validate_date_format(date_str: str) -> bool:
    """Validate if a string matches YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_required_columns(df_columns: List[str], required_columns: List[str]) -> Tuple[bool, List[str]]:
    """Check if required columns exist in the DataFrame columns."""
    missing = [col for col in required_columns if col not in df_columns]
    if missing:
        return False, missing
    return True, []
