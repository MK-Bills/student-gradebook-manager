import tkinter as tk
from ui import GradebookUI

def show_splash():
    splash = tk.Tk()
    splash.title("Loading...")
    splash.geometry("400x200")
    splash.configure(bg="#2C3E50")  # Professional dark blue

    label = tk.Label(
        splash, 
        text=" Loading Gradebook Manager...",
        font=("Arial", 14, "bold"),
        bg="#2C3E50",
        fg="white",
        pady=20
    )
    label.pack(expand=True)

    # Close splash after 1.5 seconds and start main UI
    splash.after(1500, lambda: start_main_ui(splash))
    splash.mainloop()

def start_main_ui(splash):
    splash.destroy()  # close splash window
    root = tk.Tk()
    app = GradebookUI(root)
    root.mainloop()

def main():
    show_splash()

if __name__ == "__main__":
    main()