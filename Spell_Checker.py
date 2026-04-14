import tkinter as tk
from tkinter import scrolledtext, messagebox
from spellchecker import SpellChecker

class SpellCheckerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Spell Checker")
        self.root.geometry("800x600")
        
        # Initialize the spell checker
        self.spell = SpellChecker()
        
        # Set up the GUI
        self.setup_gui()
    
    def setup_gui(self):
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title label
        title_label = tk.Label(
            main_frame, 
            text="Spell Checker", 
            font=("Arial", 24, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 20))
        
        # Input frame
        input_frame = tk.LabelFrame(main_frame, text="Input Text", font=("Arial", 12), padx=10, pady=10)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Input text area
        self.input_text = scrolledtext.ScrolledText(
            input_frame, 
            font=("Arial", 12),
            wrap=tk.WORD,
            height=8,
            bg="#f9f9f9"
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)
        
        # Buttons frame
        buttons_frame = tk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=10)
        
        # Check Spelling button
        check_button = tk.Button(
            buttons_frame,
            text="Check Spelling",
            command=self.check_spelling,
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=10
        )
        check_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear button
        clear_button = tk.Button(
            buttons_frame,
            text="Clear All",
            command=self.clear_text,
            font=("Arial", 12),
            bg="#e74c3c",
            fg="white",
            padx=20,
            pady=10
        )
        clear_button.pack(side=tk.LEFT)
        
        # Output frame
        output_frame = tk.LabelFrame(main_frame, text="Corrected Text", font=("Arial", 12), padx=10, pady=10)
        output_frame.pack(fill=tk.BOTH, expand=True)
        
        # Output text area
        self.output_text = scrolledtext.ScrolledText(
            output_frame, 
            font=("Arial", 12),
            wrap=tk.WORD,
            height=8,
            bg="#f0f8ff",
            state=tk.DISABLED
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Statistics label
        self.stats_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 10),
            fg="#7f8c8d"
        )
        self.stats_label.pack(pady=(10, 0))
    
    def check_spelling(self):
        # Get text from input
        text = self.input_text.get(1.0, tk.END).strip()
        
        if not text:
            messagebox.showwarning("No Text", "Please enter some text to check!")
            return
        
        # Split into words
        words = text.split()
        corrected_words = []
        corrections = 0
        correction_log = []
        
        # Process each word
        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                corrected_words.append(corrected_word)
                corrections += 1
                correction_log.append(f'"{word}" → "{corrected_word}"')
            else:
                corrected_words.append(word)
        
        # Join corrected words
        corrected_text = ' '.join(corrected_words)
        
        # Display corrected text
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, corrected_text)
        self.output_text.config(state=tk.DISABLED)
        
        # Update statistics
        self.stats_label.config(
            text=f"Words checked: {len(words)} | Corrections: {corrections}"
        )
        
        
    def clear_text(self):
        self.input_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.stats_label.config(text="")

def main():
    root = tk.Tk()
    app = SpellCheckerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()