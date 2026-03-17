import threading
import logging
from typing import Dict, Any, Callable
from src.services.reconciliation_service import ReconciliationService
from src.reports.summary_generator import SummaryGenerator
from src.reports.pending_payments_generator import PendingPaymentsGenerator
from src.utils.validation_utils import validate_files_exist, validate_date_format

logger = logging.getLogger(__name__)

class ReconController:
    def __init__(self):
        self.service: ReconciliationService = None
        self.summary_gen: SummaryGenerator = None
        self.pending_gen: PendingPaymentsGenerator = None

    def start_processing(self, 
                       config: Dict[str, str], 
                       start_date: str, 
                       end_date: str, 
                       output_dir: str,
                       progress_callback: Callable[[int, str], None],
                       success_callback: Callable[[str], None],
                       error_callback: Callable[[str], None]):
        """Runs the reconciliation process in a background thread."""
        
        # 1. Basic Validation
        valid, msg = validate_files_exist([
            config.get('resource'), config.get('company_ts'), config.get('client_ts')
        ])
        if not valid:
            error_callback(msg)
            return

        if not validate_date_format(start_date) or not validate_date_format(end_date):
            error_callback("Invalid date format. Please use YYYY-MM-DD.")
            return

        def task():
            try:
                # 2. Initialize Services
                self.service = ReconciliationService(config)
                self.summary_gen = SummaryGenerator(output_dir)
                self.pending_gen = PendingPaymentsGenerator(output_dir)

                # 3. Run Logic
                results = self.service.run_reconciliation(start_date, end_date, progress_callback)
                
                # 4. Generate Reports
                progress_callback(90, "Generating Excel reports...")
                summary_file = self.summary_gen.generate_recon_report(results['summary'])
                self.pending_gen.generate_pending_payments_report(results['raw_data']['client_ts'], results['raw_data']['payment'])
                
                progress_callback(100, "Done!")
                success_callback(f"Reports successfully generated in:\n{output_dir}")
                
            except Exception as e:
                logger.error(f"Processing error: {str(e)}", exc_info=True)
                error_callback(f"Processing failed: {str(e)}")

        # Start thread
        processing_thread = threading.Thread(target=task, daemon=True)
        processing_thread.start()
