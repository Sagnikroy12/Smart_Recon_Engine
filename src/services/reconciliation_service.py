import pandas as pd
import logging
from typing import Dict, List, Optional
from src.utils.excel_utils import load_excel_data, filter_by_date_range
from src.services.matching_service import match_entities
from src.services.metrics_service import calculate_timesheet_metrics, calculate_invoice_metrics, calculate_payment_metrics

logger = logging.getLogger(__name__)

class ReconciliationService:
    def __init__(self, config: Dict[str, str]):
        self.config = config
        self.resource_df = pd.DataFrame()
        self.company_ts_df = pd.DataFrame()
        self.client_ts_df = pd.DataFrame()
        self.invoice_df = pd.DataFrame()
        self.payment_df = pd.DataFrame()

    def run_reconciliation(self, start_date: str, end_date: str, progress_callback=None):
        """Main entry point for orchestration."""
        logger.info(f"Starting reconciliation from {start_date} to {end_date}")
        
        # 1. Load Data
        if progress_callback: progress_callback(10, "Loading files...")
        self._load_all_files(start_date, end_date)
        
        # 2. Match Resources (Simplified orchestration)
        if progress_callback: progress_callback(40, "Matching records...")
        # In a real app, we'd iterate over unique resources and map them across datasets
        
        # 3. Process Metrics
        if progress_callback: progress_callback(70, "Calculating metrics...")
        results = self._process_reconciliation_logic()
        
        if progress_callback: progress_callback(100, "Processing complete.")
        return results

    def _load_all_files(self, start_date, end_date):
        paths = self.config
        
        if paths.get('resource'): 
            self.resource_df = load_excel_data(paths['resource'])
        if paths.get('company_ts'): 
            df = load_excel_data(paths['company_ts'])
            self.company_ts_df = filter_by_date_range(df, 'date', start_date, end_date)
        if paths.get('client_ts'): 
            df = load_excel_data(paths['client_ts'])
            self.client_ts_df = filter_by_date_range(df, 'date', start_date, end_date)
        if paths.get('invoice'): 
            df = load_excel_data(paths['invoice'])
            self.invoice_df = filter_by_date_range(df, 'date', start_date, end_date)
        if paths.get('payment'): 
            df = load_excel_data(paths['payment'])
            self.payment_df = filter_by_date_range(df, 'date', start_date, end_date)

    def _process_reconciliation_logic(self):
        # This would be a more complex join/merge of all DFs based on 'email' or 'name'
        # For this implementation, we will produce a summary dataset
        
        summary_rows = []
        
        # Get unique identifiers (emails if possible)
        all_emails = set()
        for df in [self.company_ts_df, self.client_ts_df, self.invoice_df]:
            if 'email' in df.columns:
                all_emails.update(df['email'].dropna().unique())

        for email in sorted(all_emails):
            comp_metrics = calculate_timesheet_metrics(self.company_ts_df[self.company_ts_df['email'] == email])
            clnt_metrics = calculate_timesheet_metrics(self.client_ts_df[self.client_ts_df['email'] == email])
            inv_metrics = calculate_invoice_metrics(self.invoice_df[self.invoice_df['email'] == email])
            pay_metrics = calculate_payment_metrics(self.payment_df[self.payment_df['email'] == email])
            
            row = {
                'email': email,
                'comp_hours': comp_metrics['total_hours'],
                'client_hours': clnt_metrics['total_hours'],
                'variance_hours': clnt_metrics['total_hours'] - comp_metrics['total_hours'],
                'billed_amt': inv_metrics['billed_amt'],
                'paid_amt': pay_metrics['paid_amt'],
                'balance': inv_metrics['billed_amt'] - pay_metrics['paid_amt']
            }
            summary_rows.append(row)

        return {
            'summary': pd.DataFrame(summary_rows) if summary_rows else pd.DataFrame(columns=['email', 'comp_hours', 'client_hours', 'variance_hours', 'billed_amt', 'paid_amt', 'balance']),
            'raw_data': {
                'resource': self.resource_df,
                'company_ts': self.company_ts_df,
                'client_ts': self.client_ts_df,
                'invoice': self.invoice_df,
                'payment': self.payment_df
            }
        }
