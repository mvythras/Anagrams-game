import tkinter as tk
from tkinter import Label, messagebox, Entry
from tkinter import ttk
from end import startend
import random
from collections import Counter

# Load word list
def load_words():
    with open('woorden.txt', 'r') as f:
        return [word.strip().lower() for word in f]

WORDS_LIST = load_words()

# Pre-filter 3-6 letter words and index by length
WORDS_BY_LENGTH = {}
for word in WORDS_LIST:
    length = len(word)
    if 3 <= length <= 6:
        if length not in WORDS_BY_LENGTH:
            WORDS_BY_LENGTH[length] = []
        WORDS_BY_LENGTH[length].append(word)

# Convert to sets for O(1) lookup
for length in WORDS_BY_LENGTH:
    WORDS_BY_LENGTH[length] = set(WORDS_BY_LENGTH[length])

WORDS_6LETTER = WORDS_BY_LENGTH.get(6, set())

# Pick only 6-letter words with at least 2 vowels to make rounds easier
def _filter_6_letter_easy(words):
    vowels = set('aeiou')
    return [w for w in words if sum(1 for c in w if c in vowels) >= 2]

WORD_6LETTER_EASY = _filter_6_letter_easy(WORDS_6LETTER)

def generate_letters():
    """Generate 6 random letters using a real 6-letter word.

    This makes the round much easier, since the base word always exists.
    """
    # If we don't have many easy 6-letter words, fall back to random generation.
    if not WORD_6LETTER_EASY:
        return random.choices('aeiou', k=2) + random.choices('bcdfghjklmnpqrstvwxyz' + 'aeiou', k=4)

    base_word = random.choice(WORD_6LETTER_EASY)
    letters = list(base_word)
    random.shuffle(letters)
    return letters

def can_form_word(word, available_letters):
    """Check if a word can be formed from available letters"""
    available_count = Counter(available_letters)
    word_count = Counter(word)
    
    for letter, count in word_count.items():
        if available_count[letter] < count:
            return False
    return True

def is_valid_word(word, available_letters, found_words):
    """Check if word is valid: exists, can be formed, and not already found"""
    word_lower = word.lower()
    
    if word_lower in found_words:
        return False, "Word already found!"
    
    if word_lower not in WORDS_LIST:
        return False, "Word not in dictionary!"
    
    if not can_form_word(word_lower, available_letters):
        return False, "Cannot form word with available letters!"
    
    return True, "Valid!"

def startgame():
    root = tk.Tk()
    root.title("AN3GRAMS")
    root.geometry("500x750")
    root.configure(bg="#121421")

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - 500) // 2
    y = (screen_height - 750) // 2
    root.geometry(f"500x750+{x}+{y}")

    # Style
    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('Accent.TButton', font=('Segoe UI', 12, 'bold'), foreground='#FFFFFF', background='#4E9AF1', borderwidth=0)
    style.map('Accent.TButton', background=[('active', '#6CA6FF'), ('pressed', '#3C7EEB')])

    time_left = 60
    score = 0
    found_words = []
    
    # Generate letters
    letters = generate_letters()

    # Display letters
    letters_label = Label(root, text=" ".join(letters).upper(), font=("Segoe UI", 36, "bold"), fg="#FFFFFF", bg="#121421")
    letters_label.pack(pady=18)

    # Timer label
    timer_label = Label(root, text="01:00", font=("Segoe UI", 48, "bold"), fg="#66AF5D", bg="#121421")
    timer_label.pack(pady=(0, 10))

    # Score label
    score_label = Label(root, text=f"Score: {score}", font=("Segoe UI", 20), fg="#FFFFFF", bg="#121421")
    score_label.pack(pady=(0, 20))

    # Input field
    input_label = Label(root, text="Type your word:", font=("Segoe UI", 14), fg="#B3B8C7", bg="#121421")
    input_label.pack()
    
    word_input = ttk.Entry(root, font=("Segoe UI", 14), width=24)
    word_input.pack(pady=10)
    word_input.focus()

    # Found words display
    found_label = Label(root, text="Words found:", font=("Segoe UI", 12), fg="#B3B8C7", bg="#121421")
    found_label.pack(pady=(10, 0))
    
    found_text = Label(root, text="", font=("Segoe UI", 10), fg="#6BDC9F", bg="#121421")
    found_text.pack()

    def submit_word():
        nonlocal score, found_words
        word = word_input.get().strip()
        word_input.delete(0, tk.END)
        
        if not word:
            messagebox.showwarning("Empty", "Please type a word!")
            return
        
        valid, message = is_valid_word(word, letters, found_words)
        
        if valid:
            points = len(word)
            score += points
            found_words.append(word.lower())
            score_label.config(text=f"Score: {score}")
            found_text.config(text=", ".join(found_words))
            messagebox.showinfo("Correct!", f"'{word}' is correct! (+{points} points)")
        else:
            messagebox.showerror("Invalid", message)

    # Submit button
    submit_button = ttk.Button(root, text="Submit", command=submit_word, style='Accent.TButton')
    submit_button.pack(pady=10, ipadx=10, ipady=5)
    
    # Bind Enter key to submit
    word_input.bind('<Return>', lambda e: submit_word())

    def countdown():
        nonlocal time_left
        if time_left > 0:
            time_left -= 1
            minutes, seconds = divmod(time_left, 60)
            timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
            root.after(1000, countdown)
        else:
            root.destroy()
            startend(score, found_words)

    countdown()
    
    root.mainloop()
