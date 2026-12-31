# kill_v2.py - Kill switch for V2 (keeps log file)

import os
import sys
import subprocess
import ctypes
from ctypes import windll
import time

def show_message_box(title, message, style=0x40):
    try:
        ctypes.windll.user32.MessageBoxW(0, message, title, style)
    except:
        pass

def kill_keylogger():
    # Try to hide console if it exists
    try:
        hwnd = windll.kernel32.GetConsoleWindow()
        if hwnd:
            windll.user32.ShowWindow(hwnd, 0)
    except:
        pass
    
    killed = []
    log_file = None
    
    # Kill SystemHelperV2.exe (the keylogger)
    try:
        result = subprocess.run(
            ['taskkill', '/F', '/IM', 'SystemHelperV2.exe'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0 or 'SUCCESS' in result.stdout:
            killed.append('SystemHelperV2.exe')
    except:
        pass
    
    # Also kill SystemHelper.exe (old version)
    try:
        result = subprocess.run(
            ['taskkill', '/F', '/IM', 'SystemHelper.exe'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            killed.append('SystemHelper.exe')
    except:
        pass
    
    # Kill any python processes
    try:
        result = subprocess.run(
            ['taskkill', '/F', '/IM', 'python.exe'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            killed.append('python.exe')
    except:
        pass
    
    try:
        result = subprocess.run(
            ['taskkill', '/F', '/IM', 'python3.exe'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            killed.append('python3.exe')
    except:
        pass
    
    # Find log file
    possible_logs = [
        os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keylogger.txt'),
        os.path.join(os.environ.get('TEMP', 'C:\\Temp'), 'keylogger.txt'),
        os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'System32', 'keylogger.txt'),
        os.path.join(os.path.dirname(sys.executable), 'keylogger.txt')
    ]
    
    for possible in possible_logs:
        if os.path.exists(possible):
            log_file = possible
            break
    
    # Prepare message
    if killed:
        message = f"✅ Keylogger stopped successfully!\n\nKilled: {', '.join(killed)}\n"
    else:
        message = "❌ No keylogger processes found running.\n"
    
    if log_file:
        try:
            size = os.path.getsize(log_file)
            message += f"\n📁 Log file preserved:\n{log_file}\n📊 Size: {size:,} bytes"
        except:
            message += f"\n📁 Log file: {log_file}"
    else:
        message += "\n⚠️ No log file found."
    
    # Show message box
    show_message_box("Keylogger Stopped", message)
    
    # Exit cleanly
    sys.exit(0)

if __name__ == "__main__":
    kill_keylogger()