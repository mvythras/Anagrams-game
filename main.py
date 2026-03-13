import tkinter as tk #maakt window
from tkinter import ttk
from game import startgame


def create_main_window():
    root = tk.Tk()
    root.title("AN3GRAMS")
    root.geometry("500x750")
    root.configure(bg="#121421")

    # Center the window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - 500) // 2
    y = (screen_height - 750) // 2
    root.geometry(f"500x750+{x}+{y}")

    # Style
    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('Accent.TButton', font=('Segoe UI', 18, 'bold'), foreground='#FFFFFF', background='#4E9AF1', borderwidth=0)
    style.map('Accent.TButton', background=[('active', '#6CA6FF'), ('pressed', '#3C7EEB')])

    # Header
    header = tk.Label(root, text="AN3GRAMS", font=("Segoe UI", 36, "bold"), fg="#FFFFFF", bg="#121421")
    header.pack(pady=(50, 5))

    subtext = tk.Label(root, text="Find as many words as you can in 90 seconds", font=("Segoe UI", 14), fg="#B3B8C7", bg="#121421")
    subtext.pack(pady=(0, 40))

    def play():
        root.destroy()
        startgame()

    playbutton = ttk.Button(root, text="Play", command=play, style='Accent.TButton')
    playbutton.pack(side='bottom', pady=60, ipadx=20, ipady=10)

    root.mainloop() #houd window open totdat dicht

if __name__ == "__main__":
    create_main_window()