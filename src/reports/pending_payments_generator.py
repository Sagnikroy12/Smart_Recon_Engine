import pandas as pd
from src.reports.report_generator import ReportGenerator

class PendingPaymentsGenerator(ReportGenerator):
    def generate_pending_payments_report(self, client_df: pd.DataFrame, payment_df: pd.DataFrame):
        """
        Identify records in client data but missing in payments.
        Uses a dummy join logic for now.
        """
        filename = self.generate_filename("Pending_Payments")
        
        # Simple logic: merge and find mismatches
        # In a real scenario, this would use email + week identifier
        pending_df = pd.DataFrame()
        if not client_df.empty and 'email' in client_df.columns:
            # Group client data by email
            client_sums = client_df.groupby('email').size().reset_index(name='client_entries')
            
            if not payment_df.empty and 'email' in payment_df.columns:
                payment_sums = payment_df.groupby('email').size().reset_index(name='payment_entries')
                pending_df = pd.merge(client_sums, payment_sums, on='email', how='left').fillna(0)
                pending_df = pending_df[pending_df['payment_entries'] == 0]
            else:
                pending_df = client_sums
                
        return self.save_to_excel({'Pending Payments': pending_df}, filename)
