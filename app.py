import threading
import tkinter as tk
from gui import VirtualRoomApp
from server import run_flask
from utils import simulate_environment

if __name__ == "__main__":
    # Start Flask backend in background
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    # Start environment simulation
    env_thread = threading.Thread(target=simulate_environment, daemon=True)
    env_thread.start()

    # Launch GUI
    root = tk.Tk()
    app_gui = VirtualRoomApp(root)
    root.mainloop()

    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("Shutting down...")
