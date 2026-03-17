import pandas as pd
from typing import Dict, Any

def calculate_timesheet_metrics(df: pd.DataFrame, hour_col: str = 'hours', status_col: str = 'status') -> Dict[str, float]:
    """Calculate basic metrics from a timesheet DataFrame."""
    if df.empty or hour_col not in df.columns:
        return {"total_hours": 0.0, "leave_days": 0}
    
    total_hours = df[hour_col].sum()
    # Assuming 'leave' or 'vacation' status for leave days
    leave_mask = df[status_col].str.lower().str.contains('leave|vacation', na=False) if status_col in df.columns else pd.Series([False]*len(df))
    leave_days = len(df[leave_mask])
    
    return {
        "total_hours": float(total_hours),
        "leave_days": int(leave_days)
    }

def calculate_invoice_metrics(df: pd.DataFrame, qty_col: str = 'quantity', amt_col: str = 'amount') -> Dict[str, float]:
    """Calculate basic metrics from an invoice DataFrame."""
    if df.empty:
        return {"billed_qty": 0.0, "billed_amt": 0.0}
    
    billed_qty = df[qty_col].sum() if qty_col in df.columns else 0.0
    billed_amt = df[amt_col].sum() if amt_col in df.columns else 0.0
    
    return {
        "billed_qty": float(billed_qty),
        "billed_amt": float(billed_amt)
    }

def calculate_payment_metrics(df: pd.DataFrame, amt_col: str = 'amount') -> Dict[str, float]:
    """Calculate basic metrics from a payment DataFrame."""
    if df.empty or amt_col not in df.columns:
        return {"paid_amt": 0.0}
    
    paid_amt = df[amt_col].sum()
    return {"paid_amt": float(paid_amt)}

def compute_variance(client_val: float, company_val: float) -> float:
    """Compute difference between two values."""
    return client_val - company_val
