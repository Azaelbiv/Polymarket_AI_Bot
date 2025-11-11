# gui.py - version minimale pour lancer la GUI (Tkinter)
import tkinter as tk
from tkinter import ttk, scrolledtext
from threading import Thread
import os
from main import run_cycle

LOG_FILE = "bot.log"
RUNNING = False

class BotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Polymarket AI Bot - Minimal GUI")
        self.root.geometry("700x500")

        self.start_button = ttk.Button(root, text="Start Bot", command=self.start_bot)
        self.start_button.pack(pady=6)
        self.stop_button = ttk.Button(root, text="Stop Bot", command=self.stop_bot)
        self.stop_button.pack(pady=6)

        self.log_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=80, height=20)
        self.log_area.pack(padx=10, pady=10)

        self.update_log()

    def start_bot(self):
        global RUNNING
        if not RUNNING:
            RUNNING = True
            Thread(target=self.run_loop, daemon=True).start()

    def stop_bot(self):
        global RUNNING
        RUNNING = False

    def run_loop(self):
        while RUNNING:
            run_cycle(test_limit=1)
            import time; time.sleep(5)

    def update_log(self):
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, 'r') as f:
                content = f.read()
                self.log_area.delete(1.0, tk.END)
                self.log_area.insert(tk.END, content)
        self.root.after(2000, self.update_log)

if __name__ == "__main__":
    root = tk.Tk()
    app = BotGUI(root)
    root.mainloop()
