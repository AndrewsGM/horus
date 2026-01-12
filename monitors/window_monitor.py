import win32gui
import win32con
import time

class WindowMonitor:
    def __init__(self, db, blip, ai):
        self.db = db
        self.blip = blip
        self.ai = ai
        self.known_errors = ["ODBC", "Access Error", "Database Connection Failed"]

    def start(self):
        while True:
            win32gui.EnumWindows(self._callback, None)
            time.sleep(2)

    def _callback(self, hwnd, extra):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            for error in self.known_errors:
                if error.lower() in title.lower():
                    self._handle_error(title, hwnd)

    def _handle_error(self, title, hwnd):
        # Prevent duplicate reporting
        if not self.db.is_error_reported(title):
            print(f"Erro detectado: {title}")
            
            # AI Analysis
            suggestion = self.ai.analyze_and_suggest("ODBC_WINDOW", title)
            
            # log to DB
            self.db.log_error("ODBC_WINDOW", f"{title} | Sugestão: {suggestion}")
            
            # Send to Blip
            self.blip.create_ticket(
                f"Erro de Sistema: {title}", 
                f"Erro OBD detectado via janela ativa.\n\nSugestão da IA: {suggestion}"
            )
