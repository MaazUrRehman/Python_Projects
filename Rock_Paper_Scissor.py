import tkinter as tk
from tkinter import ttk, messagebox
import random
import os
from PIL import Image, ImageTk

class RockPaperScissorsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors Game")
        self.root.geometry("900x600")
        self.root.configure(bg='#2c3e50')
        
        # Initialize game variables
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        
        # Define game options
        self.options = ["Rock", "Paper", "Scissors"]
        
        # Create images dictionary (we'll create simple colored shapes for this example)
        self.images = {}
        self.create_images()
        
        # Setup the GUI
        self.setup_gui()
        
    def create_images(self):
        """Create simple images for Rock, Paper, Scissors"""
        # Colors for each option
        colors = {
            "Rock": "#3498db",  # Blue
            "Paper": "#e74c3c",  # Red
            "Scissors": "#2ecc71"  # Green
        }
        
        # In a real implementation, you would load actual images
        
        
    def setup_gui(self):
        """Create and arrange all GUI elements"""
        
        # Main container with padding
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title Label
        title_label = tk.Label(
            main_frame, 
            text="Rock Paper Scissors", 
            font=("Arial", 28, "bold"),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        title_label.pack(pady=(0, 20))
        
        # Score Frame
        score_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        score_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Score Labels
        score_text = f"Player: {self.player_score}  |  Computer: {self.computer_score}  |  Ties: {self.tie_score}"
        self.score_label = tk.Label(
            score_frame,
            text=score_text,
            font=("Arial", 18, "bold"),
            bg='#34495e',
            fg='#f1c40f'
        )
        self.score_label.pack(pady=10, padx=20)
        
        # Game Area Frame
        game_area = tk.Frame(main_frame, bg='#2c3e50')
        game_area.pack(fill=tk.BOTH, expand=True)
        
        # Player Choice Frame (Left)
        player_frame = tk.Frame(game_area, bg='#2c3e50')
        player_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        player_label = tk.Label(
            player_frame,
            text="YOUR CHOICE",
            font=("Arial", 16, "bold"),
            bg='#2c3e50',
            fg='#3498db'
        )
        player_label.pack(pady=(0, 10))
        
        # Player Choice Buttons
        self.player_choice_var = tk.StringVar(value="")
        
        button_frame = tk.Frame(player_frame, bg='#2c3e50')
        button_frame.pack()
        
        # Rock Button
        rock_btn = tk.Button(
            button_frame,
            text="ROCK",
            font=("Arial", 14, "bold"),
            bg='#3498db',
            fg='white',
            width=12,
            height=2,
            command=lambda: self.make_choice("Rock")
        )
        rock_btn.grid(row=0, column=0, padx=10, pady=10)
        
        # Paper Button
        paper_btn = tk.Button(
            button_frame,
            text="PAPER",
            font=("Arial", 14, "bold"),
            bg='#e74c3c',
            fg='white',
            width=12,
            height=2,
            command=lambda: self.make_choice("Paper")
        )
        paper_btn.grid(row=0, column=1, padx=10, pady=10)
        
        # Scissors Button
        scissors_btn = tk.Button(
            button_frame,
            text="SCISSORS",
            font=("Arial", 14, "bold"),
            bg='#2ecc71',
            fg='white',
            width=12,
            height=2,
            command=lambda: self.make_choice("Scissors")
        )
        scissors_btn.grid(row=0, column=2, padx=10, pady=10)
        
        # Player Selection Display
        self.player_display = tk.Label(
            player_frame,
            text="Waiting for your choice...",
            font=("Arial", 14),
            bg='#2c3e50',
            fg='#bdc3c7',
            height=3
        )
        self.player_display.pack(pady=20)
        
        # VS Label (Middle)
        vs_frame = tk.Frame(game_area, bg='#2c3e50')
        vs_frame.pack(side=tk.LEFT, fill=tk.Y, padx=20)
        
        vs_label = tk.Label(
            vs_frame,
            text="VS",
            font=("Arial", 24, "bold"),
            bg='#2c3e50',
            fg='#f1c40f'
        )
        vs_label.pack(expand=True)
        
        # Computer Choice Frame (Right)
        computer_frame = tk.Frame(game_area, bg='#2c3e50')
        computer_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        computer_label = tk.Label(
            computer_frame,
            text="COMPUTER'S CHOICE",
            font=("Arial", 16, "bold"),
            bg='#2c3e50',
            fg='#e74c3c'
        )
        computer_label.pack(pady=(0, 10))
        
        # Computer Choice Display
        self.computer_display = tk.Label(
            computer_frame,
            text="Waiting...",
            font=("Arial", 14),
            bg='#2c3e50',
            fg='#bdc3c7',
            height=3
        )
        self.computer_display.pack(pady=20)
        
        # Result Display
        self.result_display = tk.Label(
            main_frame,
            text="Make your move to start the game!",
            font=("Arial", 18, "bold"),
            bg='#2c3e50',
            fg='#ecf0f1',
            height=2
        )
        self.result_display.pack(pady=20)
        
        # Control Buttons Frame
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(pady=10)
        
        # Reset Button
        reset_btn = tk.Button(
            control_frame,
            text="Reset Game",
            font=("Arial", 12),
            bg='#e67e22',
            fg='white',
            width=15,
            command=self.reset_game
        )
        reset_btn.grid(row=0, column=0, padx=10)
        
        
        
        # Exit Button
        exit_btn = tk.Button(
            control_frame,
            text="Exit Game",
            font=("Arial", 12),
            bg='#c0392b',
            fg='white',
            width=15,
            command=self.root.quit
        )
        exit_btn.grid(row=0, column=2, padx=10)
        
        
    def make_choice(self, player_choice):
        """Process the player's choice and determine the winner"""
        # Update player display
        self.player_display.config(
            text=f"You chose:\n{player_choice}",
            fg='#3498db'
        )
        
        # Generate computer choice
        computer_choice = random.choice(self.options)
        
        # Update computer display
        self.computer_display.config(
            text=f"Computer chose:\n{computer_choice}",
            fg='#e74c3c'
        )
        
        # Determine the winner
        result = self.determine_winner(player_choice, computer_choice)
        
        # Update result display with appropriate color
        result_colors = {
            "Win": "#2ecc71",  # Green
            "Lose": "#e74c3c",  # Red
            "Tie": "#f1c40f"   # Yellow
        }
        
        self.result_display.config(
            text=result,
            fg=result_colors.get(result.split()[0], "#ecf0f1")
        )
        
        # Update scores
        if "Win" in result:
            self.player_score += 1
        elif "Lose" in result:
            self.computer_score += 1
        else:
            self.tie_score += 1
            
        # Update score display
        score_text = f"Player: {self.player_score}  |  Computer: {self.computer_score}  |  Ties: {self.tie_score}"
        self.score_label.config(text=score_text)
        
        
    def determine_winner(self, player, computer):
        """Determine the game result based on choices"""
        if player == computer:
            return "Tie Game!"
        
        win_conditions = {
            "Rock": "Scissors",
            "Paper": "Rock",
            "Scissors": "Paper"
        }
        
        if win_conditions[player] == computer:
            return "Win! 🎉"
        else:
            return "Lose! 😞"
    
    def reset_game(self):
        """Reset all game scores and history"""
        self.player_score = 0
        self.computer_score = 0
        self.tie_score = 0
        
        
        # Update displays
        score_text = f"Player: {self.player_score}  |  Computer: {self.computer_score}  |  Ties: {self.tie_score}"
        self.score_label.config(text=score_text)
        
        self.player_display.config(text="Waiting for your choice...", fg='#bdc3c7')
        self.computer_display.config(text="Waiting...", fg='#bdc3c7')
        self.result_display.config(text="Make your move to start the game!", fg='#ecf0f1')
        
        
        messagebox.showinfo("Game Reset", "Game has been reset to initial state!")
    
    
def main():
    root = tk.Tk()
    game = RockPaperScissorsGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()