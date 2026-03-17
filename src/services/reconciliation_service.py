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
        """
        Optimized logic using vectorized Pandas operations (groupby and merge)
        to avoid manual looping and multiple filtering steps.
        """
        # 1. Aggregate Company Timesheets
        comp_agg = pd.DataFrame(columns=['email', 'comp_hours'])
        if not self.company_ts_df.empty and 'email' in self.company_ts_df.columns:
            comp_agg = self.company_ts_df.groupby('email')['hours'].sum().reset_index(name='comp_hours')

        # 2. Aggregate Client Timesheets
        clnt_agg = pd.DataFrame(columns=['email', 'client_hours'])
        if not self.client_ts_df.empty and 'email' in self.client_ts_df.columns:
            clnt_agg = self.client_ts_df.groupby('email')['hours'].sum().reset_index(name='client_hours')

        # 3. Aggregate Invoices
        inv_agg = pd.DataFrame(columns=['email', 'billed_amt'])
        if not self.invoice_df.empty and 'email' in self.invoice_df.columns:
            inv_agg = self.invoice_df.groupby('email')['amount'].sum().reset_index(name='billed_amt')

        # 4. Aggregate Payments
        pay_agg = pd.DataFrame(columns=['email', 'paid_amt'])
        if not self.payment_df.empty and 'email' in self.payment_df.columns:
            pay_agg = self.payment_df.groupby('email')['amount'].sum().reset_index(name='paid_amt')

        # 5. Merge all sources using outer joins to ensure we capture all emails
        summary_df = pd.merge(comp_agg, clnt_agg, on='email', how='outer')
        summary_df = pd.merge(summary_df, inv_agg, on='email', how='outer')
        summary_df = pd.merge(summary_df, pay_agg, on='email', how='outer').fillna(0)

        # 6. Calculate variance and balance
        summary_df['variance_hours'] = summary_df['client_hours'] - summary_df['comp_hours']
        summary_df['balance'] = summary_df['billed_amt'] - summary_df['paid_amt']

        # Ensure correct column order
        cols = ['email', 'comp_hours', 'client_hours', 'variance_hours', 'billed_amt', 'paid_amt', 'balance']
        summary_df = summary_df.reindex(columns=cols).fillna(0)

        return {
            'summary': summary_df,
            'raw_data': {
                'resource': self.resource_df,
                'company_ts': self.company_ts_df,
                'client_ts': self.client_ts_df,
                'invoice': self.invoice_df,
                'payment': self.payment_df
            }
        }
