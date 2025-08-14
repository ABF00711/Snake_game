import tkinter as tk
from tkinter import messagebox, font
import random
import time

class SnakeGameGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🐍 Snake Game - GUI Edition")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        # Game settings
        self.board_width = 600
        self.board_height = 600
        self.cell_size = 20
        self.cols = self.board_width // self.cell_size
        self.rows = self.board_height // self.cell_size
        
        # Game state
        self.snake = [(self.cols//2, self.rows//2)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.food = self.generate_food()
        self.score = 0
        self.high_score = self.load_high_score()
        self.game_running = False
        self.game_over = False
        
        # Colors
        self.colors = {
            'bg': '#34495e',
            'snake_head': '#27ae60',
            'snake_body': '#2ecc71',
            'food': '#e74c3c',
            'border': '#ecf0f1',
            'text': '#ecf0f1',
            'score_bg': '#2c3e50'
        }
        
        self.setup_ui()
        self.center_window()
        
    def setup_ui(self):
        """Setup the game user interface"""
        # Title frame
        title_frame = tk.Frame(self.root, bg='#2c3e50')
        title_frame.pack(pady=10)
        
        title_font = font.Font(family="Arial", size=24, weight="bold")
        title_label = tk.Label(title_frame, text="🐍 SNAKE GAME", 
                              font=title_font, fg='#ecf0f1', bg='#2c3e50')
        title_label.pack()
        
        # Score frame
        score_frame = tk.Frame(self.root, bg='#2c3e50')
        score_frame.pack(pady=5)
        
        score_font = font.Font(family="Arial", size=12, weight="bold")
        self.score_label = tk.Label(score_frame, text=f"Score: {self.score}", 
                                   font=score_font, fg='#f39c12', bg='#2c3e50')
        self.score_label.pack(side=tk.LEFT, padx=20)
        
        self.high_score_label = tk.Label(score_frame, text=f"High Score: {self.high_score}", 
                                        font=score_font, fg='#27ae60', bg='#2c3e50')
        self.high_score_label.pack(side=tk.RIGHT, padx=20)
        
        # Game canvas
        self.canvas = tk.Canvas(self.root, width=self.board_width, height=self.board_height,
                               bg=self.colors['bg'], highlightbackground=self.colors['border'],
                               highlightthickness=2)
        self.canvas.pack(pady=10)
        
        # Control buttons frame
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(pady=10)
        
        button_font = font.Font(family="Arial", size=10, weight="bold")
        
        self.start_button = tk.Button(button_frame, text="Start Game", font=button_font,
                                     bg='#27ae60', fg='white', padx=20, pady=5,
                                     command=self.start_game, relief=tk.FLAT)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.pause_button = tk.Button(button_frame, text="Pause", font=button_font,
                                     bg='#f39c12', fg='white', padx=20, pady=5,
                                     command=self.pause_game, relief=tk.FLAT, state=tk.DISABLED)
        self.pause_button.pack(side=tk.LEFT, padx=5)
        
        self.restart_button = tk.Button(button_frame, text="Restart", font=button_font,
                                       bg='#e74c3c', fg='white', padx=20, pady=5,
                                       command=self.restart_game, relief=tk.FLAT)
        self.restart_button.pack(side=tk.LEFT, padx=5)
        
        # Instructions
        instructions_font = font.Font(family="Arial", size=10)
        instructions = tk.Label(self.root, text="Use Arrow Keys or WASD to control the snake",
                               font=instructions_font, fg='#bdc3c7', bg='#2c3e50')
        instructions.pack(pady=5)
        
        # Bind keyboard events
        self.root.bind('<Key>', self.on_key_press)
        self.root.focus_set()
        
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def load_high_score(self):
        """Load high score from file"""
        try:
            with open('snake_gui_high_score.txt', 'r') as f:
                return int(f.read().strip())
        except:
            return 0
    
    def save_high_score(self):
        """Save high score to file"""
        if self.score > self.high_score:
            self.high_score = self.score
            with open('snake_gui_high_score.txt', 'w') as f:
                f.write(str(self.high_score))
            self.high_score_label.config(text=f"High Score: {self.high_score}")
            
    def generate_food(self):
        """Generate food at random position"""
        while True:
            food = (random.randint(1, self.cols-2), random.randint(1, self.rows-2))
            if food not in self.snake:
                return food
    
    def start_game(self):
        """Start the game"""
        if not self.game_running:
            self.game_running = True
            self.game_over = False
            self.start_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)
            self.game_loop()
    
    def pause_game(self):
        """Pause/unpause the game"""
        if self.game_running and not self.game_over:
            self.game_running = False
            self.pause_button.config(text="Resume")
            self.start_button.config(state=tk.NORMAL)
        else:
            self.game_running = True
            self.pause_button.config(text="Pause")
            self.start_button.config(state=tk.DISABLED)
            self.game_loop()
    
    def restart_game(self):
        """Restart the game"""
        self.snake = [(self.cols//2, self.rows//2)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.food = self.generate_food()
        self.score = 0
        self.game_running = False
        self.game_over = False
        
        self.score_label.config(text=f"Score: {self.score}")
        self.start_button.config(state=tk.NORMAL, text="Start Game")
        self.pause_button.config(state=tk.DISABLED, text="Pause")
        
        self.draw_game()
    
    def on_key_press(self, event):
        """Handle keyboard input"""
        key = event.keysym.lower()
        
        # Movement controls
        if key in ['up', 'w'] and self.direction != (0, 1):
            self.next_direction = (0, -1)
        elif key in ['down', 's'] and self.direction != (0, -1):
            self.next_direction = (0, 1)
        elif key in ['left', 'a'] and self.direction != (1, 0):
            self.next_direction = (-1, 0)
        elif key in ['right', 'd'] and self.direction != (-1, 0):
            self.next_direction = (1, 0)
        elif key == 'space':
            if not self.game_over:
                self.pause_game()
        elif key == 'return':
            if self.game_over:
                self.restart_game()
    
    def move_snake(self):
        """Move the snake"""
        if not self.game_running or self.game_over:
            return False
            
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # Check collisions
        if (new_head[0] < 0 or new_head[0] >= self.cols or 
            new_head[1] < 0 or new_head[1] >= self.rows or
            new_head in self.snake):
            return False
        
        self.snake.insert(0, new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            self.score_label.config(text=f"Score: {self.score}")
            self.food = self.generate_food()
            
            # Increase game speed slightly
            if hasattr(self, 'game_speed'):
                self.game_speed = max(50, self.game_speed - 2)
        else:
            self.snake.pop()
            
        return True
    
    def draw_game(self):
        """Draw the game state"""
        self.canvas.delete("all")
        
        # Draw grid (optional)
        for i in range(0, self.board_width, self.cell_size):
            self.canvas.create_line(i, 0, i, self.board_height, fill='#455a64', width=1)
        for i in range(0, self.board_height, self.cell_size):
            self.canvas.create_line(0, i, self.board_width, i, fill='#455a64', width=1)
        
        # Draw snake
        for i, (x, y) in enumerate(self.snake):
            x1, y1 = x * self.cell_size, y * self.cell_size
            x2, y2 = x1 + self.cell_size, y1 + self.cell_size
            
            if i == 0:  # Head
                self.canvas.create_oval(x1+2, y1+2, x2-2, y2-2, 
                                       fill=self.colors['snake_head'], outline='#1e8449', width=2)
                # Draw eyes
                eye_size = 3
                self.canvas.create_oval(x1+6, y1+6, x1+6+eye_size, y1+6+eye_size, 
                                       fill='white', outline='black')
                self.canvas.create_oval(x2-9, y1+6, x2-9+eye_size, y1+6+eye_size, 
                                       fill='white', outline='black')
            else:  # Body
                self.canvas.create_rectangle(x1+1, y1+1, x2-1, y2-1, 
                                           fill=self.colors['snake_body'], outline='#27ae60', width=1)
        
        # Draw food with animation effect
        fx, fy = self.food
        fx1, fy1 = fx * self.cell_size, fy * self.cell_size
        fx2, fy2 = fx1 + self.cell_size, fy1 + self.cell_size
        
        # Animated food with pulsing effect
        pulse = int(time.time() * 10) % 6
        size_offset = pulse if pulse < 3 else 6 - pulse
        
        self.canvas.create_oval(fx1+size_offset, fy1+size_offset, fx2-size_offset, fy2-size_offset,
                               fill=self.colors['food'], outline='#c0392b', width=2)
    
    def game_loop(self):
        """Main game loop"""
        if not hasattr(self, 'game_speed'):
            self.game_speed = 150
            
        if self.move_snake():
            self.draw_game()
            self.root.after(self.game_speed, self.game_loop)
        else:
            self.game_over = True
            self.game_running = False
            self.save_high_score()
            
            self.start_button.config(state=tk.NORMAL, text="Start Game")
            self.pause_button.config(state=tk.DISABLED)
            
            # Show game over message
            is_high_score = self.score > (self.high_score - self.score)
            message = f"Game Over!\\n\\nFinal Score: {self.score}"
            if is_high_score:
                message += "\\n🎉 New High Score! 🎉"
            message += "\\n\\nPress Enter to restart or click Restart button"
            
            messagebox.showinfo("Game Over", message)
    
    def run(self):
        """Start the GUI application"""
        self.draw_game()
        self.root.mainloop()

if __name__ == "__main__":
    game = SnakeGameGUI()
    game.run()
