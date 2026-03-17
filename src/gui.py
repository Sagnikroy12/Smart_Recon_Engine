import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from src.controllers.recon_controller import ReconController
import os

class SmartReconGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Recon Engine - Professional Edition")
        self.root.geometry("800x650")
        self.controller = ReconController()
        
        # Color Theme (Simple modern)
        self.bg_color = "#f0f0f0"
        self.primary_color = "#2c3e50"
        self.root.configure(bg=self.bg_color)
        
        self._setup_ui()

    def _setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg=self.primary_color, height=60)
        header.pack(fill=tk.X)
        tk.Label(header, text="SMART RECON ENGINE", fg="white", bg=self.primary_color, font=("Helvetica", 16, "bold")).pack(pady=15)

        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # File Inputs
        file_frame = tk.LabelFrame(main_frame, text="Input Datasets (Excel)", padx=10, pady=10, bg=self.bg_color)
        file_frame.pack(fill=tk.X, pady=10)

        self.paths = {}
        self._add_file_selector(file_frame, "Resource File:", 'resource')
        self._add_file_selector(file_frame, "Company Timesheet:", 'company_ts')
        self._add_file_selector(file_frame, "Client Timesheet:", 'client_ts')
        self._add_file_selector(file_frame, "Invoice File:", 'invoice')
        self._add_file_selector(file_frame, "Payment File:", 'payment')

        # Config Frame
        config_frame = tk.LabelFrame(main_frame, text="Configuration & Metadata", padx=10, pady=10, bg=self.bg_color)
        config_frame.pack(fill=tk.X, pady=10)

        # Dates
        tk.Label(config_frame, text="Start Date (YYYY-MM-DD):", bg=self.bg_color).grid(row=0, column=0, sticky='w')
        self.start_date_ent = tk.Entry(config_frame)
        self.start_date_ent.insert(0, "2024-01-01")
        self.start_date_ent.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(config_frame, text="End Date (YYYY-MM-DD):", bg=self.bg_color).grid(row=0, column=2, sticky='w')
        self.end_date_ent = tk.Entry(config_frame)
        self.end_date_ent.insert(0, "2024-03-31")
        self.end_date_ent.grid(row=0, column=3, padx=10, pady=5)

        # Output Folder
        tk.Label(config_frame, text="Output Directory:", bg=self.bg_color).grid(row=1, column=0, sticky='w')
        self.output_path_var = tk.StringVar(value=os.path.join(os.path.expanduser("~"), "Documents", "Recon_Outputs"))
        tk.Entry(config_frame, textvariable=self.output_path_var, width=40).grid(row=1, column=1, columnspan=2, padx=10, pady=5)
        tk.Button(config_frame, text="Browse", command=self._browse_output).grid(row=1, column=3)

        # Progress
        self.progress_var = tk.DoubleVar()
        self.status_var = tk.StringVar(value="Ready")
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill=tk.X, pady=20)
        self.status_lbl = tk.Label(main_frame, textvariable=self.status_var, bg=self.bg_color, font=("Helvetica", 10, "italic"))
        self.status_lbl.pack()

        # Action Buttons
        btn_frame = tk.Frame(main_frame, bg=self.bg_color)
        btn_frame.pack(pady=20)
        
        self.process_btn = tk.Button(btn_frame, text="GENERATE RECONCILIATION REPORT", 
                                   command=self._on_run, bg="#27ae60", fg="white", 
                                   font=("Helvetica", 12, "bold"), padx=20, pady=10)
        self.process_btn.pack()

    def _add_file_selector(self, parent, label, key):
        row = len(self.paths)
        tk.Label(parent, text=label, bg=self.bg_color).grid(row=row, column=0, sticky='w', pady=5)
        var = tk.StringVar()
        self.paths[key] = var
        tk.Entry(parent, textvariable=var, width=50).grid(row=row, column=1, padx=10)
        tk.Button(parent, text="Browse", command=lambda: self._browse_file(var)).grid(row=row, column=2)

    def _browse_file(self, var):
        filename = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls *.xlsm")])
        if filename:
            var.set(filename)

    def _browse_output(self):
        path = filedialog.askdirectory()
        if path:
            self.output_path_var.set(path)

    def _on_run(self):
        config = {k: v.get() for k, v in self.paths.items()}
        start_date = self.start_date_ent.get()
        end_date = self.end_date_ent.get()
        output_dir = self.output_path_var.get()

        # Disable UI
        self.process_btn.config(state=tk.DISABLED)
        
        def update_progress(val, msg):
            self.root.after(0, lambda: self.progress_var.set(val))
            self.root.after(0, lambda: self.status_var.set(msg))

        def on_success(msg):
            self.root.after(0, lambda: self.process_btn.config(state=tk.NORMAL))
            self.root.after(0, lambda: messagebox.showinfo("Success", msg))

        def on_error(msg):
            self.root.after(0, lambda: self.process_btn.config(state=tk.NORMAL))
            self.root.after(0, lambda: messagebox.showerror("Error", msg))

        self.controller.start_processing(config, start_date, end_date, output_dir, update_progress, on_success, on_error)

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartReconGUI(root)
    root.mainloop()
