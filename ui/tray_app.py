import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading
import os
import sys

class TrayUI:
    def __init__(self, db):
        self.db = db
        self.root = tk.Tk()
        self.root.title("Horus Monitor - Dashboard")
        self.root.geometry("500x400")
        
        # UI Elements
        self.header = tk.Label(self.root, text="Monitoramento de ERP Horus", font=("Arial", 14, "bold"), pady=10)
        self.header.pack()
        
        self.status_label = tk.Label(self.root, text="Status: ATIVO", fg="green", font=("Arial", 10, "bold"))
        self.status_label.pack()

        self.label_log = tk.Label(self.root, text="Últimas Ocorrências:", pady=5)
        self.label_log.pack()
        
        self.log_area = scrolledtext.ScrolledText(self.root, width=60, height=15)
        self.log_area.pack(padx=10, pady=10)
        
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=10)
        
        self.btn_refresh = tk.Button(self.btn_frame, text="Atualizar", command=self.refresh_logs, width=15)
        self.btn_refresh.grid(row=0, column=0, padx=5)
        
        self.btn_exit = tk.Button(self.btn_frame, text="Minimizar", command=self.minimize_to_tray, width=15)
        self.btn_exit.grid(row=0, column=1, padx=5)

        # Handle window close (minimize instead of close)
        self.root.protocol("WM_DELETE_WINDOW", self.minimize_to_tray)
        
        # Initial load
        self.refresh_logs()

    def refresh_logs(self):
        self.log_area.delete('1.0', tk.END)
        errors = self.db.get_recent_errors(20)
        if not errors:
            self.log_area.insert(tk.END, "Nenhum erro detectado ainda.\n")
        else:
            for err in errors:
                self.log_area.insert(tk.END, f"[{err[3]}] {err[1]}: {err[2]}\n")

    def minimize_to_tray(self):
        messagebox.showinfo("Informação", "O sistema continuará rodando em segundo plano.")
        self.root.withdraw()

    def quit_app(self):
        self.root.destroy()
        os._exit(0)

    def start(self):
        print("Dashboard iniciado.")
        self.root.mainloop()
