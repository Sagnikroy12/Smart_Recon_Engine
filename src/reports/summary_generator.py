import pandas as pd
from src.reports.report_generator import ReportGenerator

class SummaryGenerator(ReportGenerator):
    def generate_recon_report(self, summary_df: pd.DataFrame, project_df: pd.DataFrame = None):
        """Generate the main reconciliation report."""
        filename = self.generate_filename("Recon_Report")
        
        sheets = {
            'Recon Summary': summary_df,
            # 'Project Summary': project_df if project_df is not None else pd.DataFrame()
        }
        
        return self.save_to_excel(sheets, filename)
