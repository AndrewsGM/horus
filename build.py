import PyInstaller.__main__
import os
import subprocess
import time
from PyInstaller.utils.hooks import collect_submodules, collect_data_files

# Kill running instances of the app to avoid PermissionError during build
try:
    os.system("taskkill /f /im HorusMonitor.exe")
    os.system("taskkill /f /im HorussoftMonitor.exe")
    time.sleep(1) # Wait for release
except:
    pass

# Collect submodules and data for libraries that use dynamic imports
hidden_imports = (
    collect_submodules('langchain') + 
    collect_submodules('langchain_community') + 
    collect_submodules('langchain_core') +
    ['win32gui', 'win32con', 'psutil', 'watchdog', 'dotenv']
)

datas = (
    collect_data_files('langchain') + 
    collect_data_files('langchain_community') + 
    collect_data_files('langchain_core') +
    [('data', 'data'), ('ai', 'ai'), ('monitors', 'monitors'), ('ui', 'ui'), ('integrations', 'integrations')]
)

# Attempt to build with primary name
exe_name = "HorusMonitor"
dist_path = os.path.join("dist", f"{exe_name}.exe")

if os.path.exists(dist_path):
    try:
        with open(dist_path, "a+b") as f:
            pass # Check if writable
    except PermissionError:
        exe_name = "HorusMonitor_v3"
        print(f"Alerta: Arquivo original travado. Gerando como {exe_name}.exe")

# Create executable
PyInstaller.__main__.run([
    'main.py',
    f'--name={exe_name}',
    '--onefile',
    '--windowed',
    '--clean',
    *[f'--hidden-import={i}' for i in hidden_imports],
    *[f'--add-data={d[0]};{d[1]}' for d in datas],
])

print(f"Build concluído. O executável '{exe_name}.exe' está na pasta 'dist'.")
