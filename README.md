# Smart Recon Engine

A modular, extensible, and production-grade reconciliation system designed to compare multiple structured datasets (Excel files) and produce detailed reconciliation reports.

## Features

- **Multi-Source Reconciliation**: Compare Resource files, Company Timesheets, Client Timesheets, Invoices, and Payments.
- **Modern GUI**: Built with Tkinter, featuring a clean layout, progress tracking, and non-blocking background processing.
- **Fuzzy Matching**: Intelligent entity matching using `rapidfuzz` (Primary Key: Email, Fallback: Name).
- **Generic Metrics**: Reusable logic for calculating hours, billing, and payment variances.
- **Professional Reporting**: Styled Excel outputs with auto-formatted columns and timestamped filenames.
- **Extensible Architecture**: Clean separation between UI, Controller, Service, and Utility layers.

## Project Structure

```text
smart_recon_engine/
  ├── src/
  │   ├── main.py                # Entry point
  │   ├── gui.py                 # Tkinter Modern UI
  │   ├── controllers/           # Business logic orchestration
  │   │   └── recon_controller.py
  │   ├── services/              # Core processing services
  │   │   ├── reconciliation_service.py
  │   │   ├── metrics_service.py
  │   │   └── matching_service.py
  │   ├── utils/                 # Reusable helpers
  │   │   ├── file_utils.py
  │   │   ├── excel_utils.py
  │   │   └── validation_utils.py
  │   └── reports/               # Excel generation logic
  │       ├── report_generator.py
  │       ├── summary_generator.py
  │       └── pending_payments_generator.py
  ├── requirements.txt
  └── README.md
```

## How to Run

1. **Setup Virtual Environment**:
   ```bash
   python -m venv .venv
   # On Windows:
   .\.venv\Scripts\Activate.ps1   # PowerShell
   .venv\Scripts\activate         # Command Prompt
   # On macOS/Linux:
   source .venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Application**:
   ```bash
   python src/main.py
   ```

## Design Philosophy

- **Decoupling**: The GUI never directly touches the data processing logic. The `ReconController` manages the communication between the UI and the service layer.
- **Safe Normalization**: All incoming Excel columns are normalized (trimmed, lowercased, underscores replaced) to ensure robustness against varying input formats.
- **Modular Services**: Each service has a single responsibility, making it easy to swap or extend (e.g., adding a SQL database source instead of Excel).
