import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os

class LogHandler(FileSystemEventHandler):
    def __init__(self, db, blip, ai):
        self.db = db
        self.blip = blip
        self.ai = ai

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith(".log"):
            self._process_log(event.src_path)

    def _process_log(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                # Read last lines
                lines = f.readlines()[-10:]
                content = "".join(lines)
                
                # Simple pattern for errors
                if "error" in content.lower() or "fail" in content.lower():
                    if not self.db.is_error_reported(content[:100]):
                        print(f"Erro detectado no log: {file_path}")
                        suggestion = self.ai.analyze_and_suggest("LOG_ERROR", content[-200:])
                        self.db.log_error("LOG_FILE", f"{file_path}: {content[:100]}")
                        self.blip.create_ticket(
                            f"Erro detectado no Log: {os.path.basename(file_path)}",
                            f"Conteúdo:\n{content}\n\nSugestão IA: {suggestion}"
                        )
        except Exception as e:
            print(f"Erro ao ler log {file_path}: {e}")

class LogWatcher:
    def __init__(self, db, blip, ai, path_to_watch="."):
        self.path = path_to_watch
        self.event_handler = LogHandler(db, blip, ai)
        self.observer = Observer()

    def start(self):
        print(f"Monitorando arquivos de log em: {os.path.abspath(self.path)}")
        self.observer.schedule(self.event_handler, self.path, recursive=False)
        self.observer.start()
        try:
            while True:
                time.sleep(1)
        except Exception:
            self.observer.stop()
        self.observer.join()
