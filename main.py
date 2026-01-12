import time
import threading
import os
import sys
import logging
import winreg
import ctypes
from monitors.window_monitor import WindowMonitor
from monitors.process_monitor import ProcessMonitor
from monitors.network_monitor import NetworkMonitor
from monitors.log_watcher import LogWatcher
from integrations.blip_client import BlipClient
from data.database import Database
from ai.analyzer import AIAnalyzer
from ui.tray_app import TrayUI

# Global mutex to ensure single instance
mutex = None

def is_already_running():
    global mutex
    app_id = "Global\\Horus_Unique_Mutex"
    mutex = ctypes.windll.kernel32.CreateMutexW(None, False, app_id)
    if ctypes.windll.kernel32.GetLastError() == 183: # ERROR_ALREADY_EXISTS
        return True
    return False

def set_auto_run():
    """Adds the app to Windows Registry to run on startup."""
    try:
        app_name = "HorusMonitor"
        if getattr(sys, 'frozen', False):
            path = sys.executable
        else:
            path = os.path.abspath(sys.argv[0])
            
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, f'"{path}"')
        winreg.CloseKey(key)
        print("Auto-run configurado.")
    except Exception as e:
        print(f"Erro ao configurar auto-run: {e}")

def get_base_path():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def main():
    base_path = get_base_path()
    
    # If already running, we might just want to show the UI if possible, 
    # but for now let's just alert and exit to avoid DB locks.
    if is_already_running():
        try:
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showinfo("Horus Monitor", "O sistema já está em execução em segundo plano.")
            root.destroy()
        except:
            pass
        sys.exit(0)

    try:
        os.chdir(base_path)
        logging.basicConfig(
            filename=os.path.join(base_path, 'monitor.log'),
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        logging.info("Iniciando Horus Monitor...")
        
        set_auto_run()
        
        db_path = os.path.join(base_path, "horus.db")
        db = Database(db_path)
        blip = BlipClient()
        ai = AIAnalyzer()
        
        window_monitor = WindowMonitor(db, blip, ai)
        process_monitor = ProcessMonitor(db, blip)
        network_monitor = NetworkMonitor(db, blip)
        
        log_dir = os.path.join(base_path, "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        log_watcher = LogWatcher(db, blip, ai, path_to_watch=log_dir)
        
        ui = TrayUI(db)
        
        # Start monitors
        threads = [
            threading.Thread(target=window_monitor.start, daemon=True),
            threading.Thread(target=process_monitor.start, daemon=True),
            threading.Thread(target=network_monitor.start, daemon=True),
            threading.Thread(target=log_watcher.start, daemon=True)
        ]
        
        for t in threads:
            t.start()
            
        logging.info("Monitoramento ativo.")
        ui.start()
        
    except Exception as e:
        error_msg = f"Falha crítica: {e}"
        logging.error(error_msg)
        try:
            import tkinter as tk
            from tkinter import messagebox
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Erro de Inicialização", error_msg)
            root.destroy()
        except:
            pass

if __name__ == "__main__":
    main()
