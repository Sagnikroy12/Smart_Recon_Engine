import sys
import os
import tkinter as tk
import logging

# Add src to path if needed for relative imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.gui import SmartReconGUI

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler("recon_engine.log")
        ]
    )

def main():
    setup_logging()
    logger = logging.getLogger("main")
    logger.info("Initializing Smart Recon Engine...")
    
    root = tk.Tk()
    # Set icon if available
    # root.iconbitmap('icon.ico')
    
    app = SmartReconGUI(root)
    
    # Handle window closing
    def on_closing():
        if tk.messagebox.askokcancel("Quit", "Do you want to quit?"):
            root.destroy()
            sys.exit(0)
            
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
