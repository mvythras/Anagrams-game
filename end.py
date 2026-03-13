import tkinter as tk #maakt window
from tkinter import Label, messagebox
from tkinter import ttk
import subprocess

def startend(score=0, found_words=None):
    if found_words is None:
        found_words = []
    
    root = tk.Tk()
    root.title("AN3GRAMS")
    root.geometry("500x750")
    root.configure(bg="#121421")

    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('Accent.TButton', font=('Segoe UI', 16, 'bold'), foreground='#FFFFFF', background='#4E9AF1', borderwidth=0)
    style.map('Accent.TButton', background=[('active', '#6CA6FF'), ('pressed', '#3C7EEB')])

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - 500) // 2
    y = (screen_height - 750) // 2
    root.geometry(f"500x750+{x}+{y}")
    
    # Display final score
    end_label = Label(root, text="Game Over!", font=("Segoe UI", 44, "bold"), fg="#FFFFFF", bg="#121421")
    end_label.pack(pady=20)
    
    score_label = Label(root, text=f"Final Score: {score}", font=("Segoe UI", 24), fg="#F2C94C", bg="#121421")
    score_label.pack(pady=10)
    
    # Display found words
    words_label = Label(root, text="Words found:", font=("Segoe UI", 16), fg="#B3B8C7", bg="#121421")
    words_label.pack(pady=10)
    
    words_text = Label(root, text="\n".join(found_words) if found_words else "No words found", font=("Segoe UI", 12), fg="#6BDC9F", bg="#121421")
    words_text.pack()
    
    def play_again():
        root.destroy()
        subprocess.run(["C:/Users/mvyth/OneDrive/Anagrams code/.venv/Scripts/python.exe", "main.py"])
    
    play_again_button = ttk.Button(root, text="Play Again", command=play_again, style='Accent.TButton')
    play_again_button.pack(side='bottom', pady=20, ipadx=18, ipady=8)

    root.mainloop()