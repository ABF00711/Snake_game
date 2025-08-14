#!/usr/bin/env python3
"""
🐍 Snake Game Collection Launcher
A unified launcher for both terminal and GUI Snake games
"""

import tkinter as tk
from tkinter import messagebox, font
import subprocess
import sys
import os
import random
import time

# Import both game modules
try:
    import snake_game
    import snake_game_gui
    GAMES_AVAILABLE = True
except ImportError as e:
    GAMES_AVAILABLE = False
    print(f"Warning: Could not import game modules: {e}")

class SnakeGameLauncher:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🐍 Snake Game Collection")
        self.root.configure(bg='#1a1a2e')
        self.root.resizable(False, False)
        
        # Window settings
        self.window_width = 500
        self.window_height = 600
        
        self.setup_ui()
        self.center_window()
        self.animate_snake()
        
    def setup_ui(self):
        """Setup the launcher interface"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#1a1a2e', padx=30, pady=20)
        main_frame.pack(fill='both', expand=True)
        
        # Title section
        title_frame = tk.Frame(main_frame, bg='#1a1a2e')
        title_frame.pack(pady=(0, 30))
        
        # Animated title
        title_font = font.Font(family="Arial", size=28, weight="bold")
        self.title_label = tk.Label(title_frame, text="🐍 SNAKE GAME", 
                                   font=title_font, fg='#00ff88', bg='#1a1a2e')
        self.title_label.pack()
        
        subtitle_font = font.Font(family="Arial", size=12, slant="italic")
        subtitle = tk.Label(title_frame, text="Collection Launcher", 
                           font=subtitle_font, fg='#88ff88', bg='#1a1a2e')
        subtitle.pack(pady=(5, 0))
        
        # Animated snake decoration
        self.snake_frame = tk.Frame(main_frame, bg='#1a1a2e', height=60)
        self.snake_frame.pack(fill='x', pady=(0, 20))
        self.snake_frame.pack_propagate(False)
        
        self.snake_label = tk.Label(self.snake_frame, text="", 
                                   font=font.Font(family="Courier", size=12), 
                                   fg='#00ff88', bg='#1a1a2e')
        self.snake_label.pack(expand=True)
        
        # Game selection buttons
        button_frame = tk.Frame(main_frame, bg='#1a1a2e')
        button_frame.pack(fill='x', pady=20)
        
        button_font = font.Font(family="Arial", size=14, weight="bold")
        
        # Terminal game button
        self.terminal_btn = tk.Button(button_frame, 
                                     text="🖥️  Terminal Snake Game\n(Enhanced with Colors)", 
                                     font=button_font,
                                     bg='#16213e', fg='#00ff88', 
                                     activebackground='#0f172a', 
                                     activeforeground='#88ff88',
                                     relief=tk.FLAT, 
                                     padx=20, pady=15,
                                     cursor='hand2',
                                     command=self.launch_terminal_game)
        self.terminal_btn.pack(fill='x', pady=10)
        
        # GUI game button  
        self.gui_btn = tk.Button(button_frame, 
                                text="🖱️  GUI Snake Game\n(Modern Interface)", 
                                font=button_font,
                                bg='#16213e', fg='#00ff88',
                                activebackground='#0f172a', 
                                activeforeground='#88ff88', 
                                relief=tk.FLAT,
                                padx=20, pady=15,
                                cursor='hand2',
                                command=self.launch_gui_game)
        self.gui_btn.pack(fill='x', pady=10)
        
        # Info section
        info_frame = tk.Frame(main_frame, bg='#1a1a2e')
        info_frame.pack(fill='x', pady=(30, 0))
        
        info_font = font.Font(family="Arial", size=10)
        info_text = """🎮 Choose Your Gaming Experience:
        
🖥️ Terminal Version: Colorful text-based game with ANSI graphics
🖱️ GUI Version: Modern interface with smooth animations

Both games feature high score tracking and enhanced visuals!"""
        
        info_label = tk.Label(info_frame, text=info_text, 
                             font=info_font, fg='#cccccc', bg='#1a1a2e',
                             justify='left')
        info_label.pack(anchor='w')
        
        # Exit button
        exit_btn = tk.Button(main_frame, text="❌ Exit", 
                           font=font.Font(family="Arial", size=10, weight="bold"),
                           bg='#8b0000', fg='white',
                           activebackground='#660000', 
                           relief=tk.FLAT,
                           padx=15, pady=8,
                           cursor='hand2',
                           command=self.root.quit)
        exit_btn.pack(pady=(20, 0))
        
        # Status bar
        self.status_label = tk.Label(main_frame, text="Ready to play! Choose a game above.", 
                                   font=font.Font(family="Arial", size=9),
                                   fg='#888888', bg='#1a1a2e')
        self.status_label.pack(pady=(10, 0))
        
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.window_width // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.window_height // 2)
        self.root.geometry(f'{self.window_width}x{self.window_height}+{x}+{y}')
        
    def animate_snake(self):
        """Animate a simple snake in the decoration area"""
        snake_animations = [
            "●○○○○   🍎",
            " ●○○○○  🍎",
            "  ●○○○○ 🍎",
            "   ●○○○○🍎",
            "    ●○○○●",
            "     ●○○●",
            "      ●○●",
            "       ●●",
            "        ●",
            "       ●○",
            "      ●○○",
            "     ●○○○",
            "    ●○○○○",
            "   ●○○○○ 🍊",
            "  ●○○○○  🍊",
            " ●○○○○   🍊",
            "●○○○○    🍊",
        ]
        
        def update_snake():
            current_frame = int(time.time() * 2) % len(snake_animations)
            self.snake_label.config(text=snake_animations[current_frame])
            self.root.after(500, update_snake)
            
        update_snake()
    
    def launch_terminal_game(self):
        """Launch the terminal version"""
        self.status_label.config(text="Launching Terminal Snake Game...", fg='#00ff88')
        self.root.update()
        
        try:
            if GAMES_AVAILABLE:
                # Hide the launcher window
                self.root.withdraw()
                # Run the terminal game
                game = snake_game.SnakeGame()
                game.run()
                # Show launcher again when game ends
                self.root.deiconify()
                self.status_label.config(text="Terminal game finished. Choose another game!", fg='#888888')
            else:
                messagebox.showerror("Error", "Terminal game module not available!")
        except Exception as e:
            messagebox.showerror("Error", f"Could not launch terminal game: {e}")
            self.root.deiconify()
            self.status_label.config(text="Error launching terminal game.", fg='#ff4444')
    
    def launch_gui_game(self):
        """Launch the GUI version"""
        self.status_label.config(text="Launching GUI Snake Game...", fg='#00ff88')
        self.root.update()
        
        try:
            if GAMES_AVAILABLE:
                # Hide the launcher window
                self.root.withdraw()
                # Run the GUI game
                gui_game = snake_game_gui.SnakeGameGUI()
                gui_game.run()
                # Show launcher again when game ends
                self.root.deiconify()
                self.status_label.config(text="GUI game finished. Choose another game!", fg='#888888')
            else:
                messagebox.showerror("Error", "GUI game module not available!")
        except Exception as e:
            messagebox.showerror("Error", f"Could not launch GUI game: {e}")
            self.root.deiconify()
            self.status_label.config(text="Error launching GUI game.", fg='#ff4444')
    
    def run(self):
        """Start the launcher"""
        self.root.mainloop()

def main():
    """Main function to run the launcher"""
    print("🐍 Starting Snake Game Collection Launcher...")
    
    # Check if running as standalone
    if not GAMES_AVAILABLE:
        print("Warning: Game modules not found. Some features may not work.")
    
    launcher = SnakeGameLauncher()
    launcher.run()

if __name__ == "__main__":
    main()
