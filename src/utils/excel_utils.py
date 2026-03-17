import pandas as pd
import re
from typing import List, Optional

def normalize_column_name(name: str) -> str:
    """
    Normalize a column name by:
    - Trimming whitespace
    - Lowercasing
    - Replacing spaces/punctuation with underscores
    """
    if not isinstance(name, str):
        return str(name)
    
    # Lowercase and strip
    name = name.strip().lower()
    # Replace non-alphanumeric characters with underscores
    name = re.sub(r'[^a-z0-9]+', '_', name)
    # Remove leading/trailing underscores
    name = name.strip('_')
    return name

def load_excel_data(filepath: str, sheet_name: Optional[str] = 0) -> pd.DataFrame:
    """Load Excel data into a pandas DataFrame and normalize columns."""
    try:
        df = pd.read_excel(filepath, sheet_name=sheet_name)
        # Normalize columns
        df.columns = [normalize_column_name(col) for col in df.columns]
        return df
    except Exception as e:
        raise ValueError(f"Error loading Excel file {filepath}: {str(e)}")

def filter_by_date_range(df: pd.DataFrame, date_col: str, start_date: str, end_date: str) -> pd.DataFrame:
    """Filter DataFrame by a date range."""
    if date_col not in df.columns:
        return df
    
    try:
        df[date_col] = pd.to_datetime(df[date_col])
        mask = (df[date_col] >= start_date) & (df[date_col] <= end_date)
        return df.loc[mask]
    except Exception as e:
        # If date conversion fails, return original or log error
        return df

def get_unique_normalized_names(df: pd.DataFrame, name_col: str) -> List[str]:
    """Get unique names from a column, cleaned."""
    if name_col not in df.columns:
        return []
    return df[name_col].dropna().unique().tolist()
