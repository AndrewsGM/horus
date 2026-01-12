import psutil
import time
from datetime import datetime

class ProcessMonitor:
    def __init__(self, db, blip):
        self.db = db
        self.blip = blip
        self.pdv_process_name = "msaccess.exe" # Or specific PDV process
        self.timeout_threshold = 60 # seconds

    def start(self):
        while True:
            self.check_processes()
            time.sleep(5)

    def check_processes(self):
        for proc in psutil.process_iter(['pid', 'name', 'create_time']):
            try:
                if proc.info['name'].lower() == self.pdv_process_name.lower():
                    runtime = time.time() - proc.info['create_time']
                    if runtime > self.timeout_threshold:
                        self._report_timeout(proc.info['pid'], runtime)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

    def _report_timeout(self, pid, runtime):
        msg = f"PDV (PID {pid}) em execução por {int(runtime)}s"
        if not self.db.is_error_reported(msg):
            print(f"Alerta: {msg}")
            self.db.log_error("PDV_TIMEOUT", msg)
            self.blip.create_ticket("Timeout no PDV", f"O processo do PDV excedeu {self.timeout_threshold}s sem finalização.")
