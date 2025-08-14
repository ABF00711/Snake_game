import random
import time
import os
import msvcrt
import sys

# ANSI Color codes for Windows terminal
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
    # Background colors
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'
    BG_BLUE = '\033[104m'

class SnakeGame:
    def __init__(self, width=50, height=25):
        self.width = width
        self.height = height
        self.snake = [(width//2, height//2)]  # Snake starts in the middle
        self.direction = (1, 0)  # Start moving right
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.high_score = self.load_high_score()
        
        # Enable ANSI color support on Windows
        os.system('color')
        
    def load_high_score(self):
        """Load high score from file"""
        try:
            with open('snake_high_score.txt', 'r') as f:
                return int(f.read().strip())
        except:
            return 0
    
    def save_high_score(self):
        """Save high score to file"""
        if self.score > self.high_score:
            with open('snake_high_score.txt', 'w') as f:
                f.write(str(self.score))
            self.high_score = self.score
        
    def generate_food(self):
        """Generate food at a random position not occupied by snake"""
        while True:
            food = (random.randint(2, self.width-3), random.randint(2, self.height-3))
            if food not in self.snake:
                return food
    
    def draw_title(self):
        """Draw game title and info"""
        title = "🐍 SNAKE GAME 🐍"
        print(f"{Colors.CYAN}{Colors.BOLD}")
        print("╔" + "═" * (self.width + 2) + "╗")
        print(f"║{title.center(self.width + 2)}║")
        print("╚" + "═" * (self.width + 2) + "╝")
        print(f"{Colors.RESET}")
    
    def draw_game_stats(self):
        """Draw score and game statistics"""
        stats_line = f"Score: {Colors.YELLOW}{self.score}{Colors.RESET} | High Score: {Colors.GREEN}{self.high_score}{Colors.RESET} | Length: {Colors.MAGENTA}{len(self.snake)}{Colors.RESET}"
        print(stats_line)
        print()
    
    def draw(self):
        """Draw the game board with enhanced visuals"""
        os.system('cls')  # Clear screen on Windows
        
        self.draw_title()
        self.draw_game_stats()
        
        # Create the game board
        board = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        
        # Draw fancy borders
        for i in range(self.width):
            board[0][i] = '═'
            board[self.height-1][i] = '═'
        for i in range(self.height):
            board[i][0] = '║'
            board[i][self.width-1] = '║'
        
        # Draw corners
        board[0][0] = '╔'
        board[0][self.width-1] = '╗'
        board[self.height-1][0] = '╚'
        board[self.height-1][self.width-1] = '╝'
        
        # Draw snake with different colors
        for i, (x, y) in enumerate(self.snake):
            if i == 0:  # Head
                board[y][x] = f"{Colors.GREEN}●{Colors.RESET}"
            else:  # Body
                board[y][x] = f"{Colors.YELLOW}○{Colors.RESET}"
        
        # Draw food with animation effect
        food_symbols = ['🍎', '🍊', '🍌', '🍇']
        food_symbol = random.choice(food_symbols)
        board[self.food[1]][self.food[0]] = f"{Colors.RED}{food_symbol}{Colors.RESET}"
        
        # Print the board
        for i, row in enumerate(board):
            line = ''.join(str(cell) for cell in row)
            if i == 0 or i == self.height - 1:
                print(f"{Colors.BLUE}{line}{Colors.RESET}")
            else:
                print(line)
        
        # Print controls and status
        print()
        controls = f"{Colors.CYAN}Controls: {Colors.WHITE}WASD or Arrow Keys to move, Q to quit{Colors.RESET}"
        print(controls)
        
        if self.game_over:
            print()
            print(f"{Colors.RED}{Colors.BOLD}╔{'═' * 30}╗{Colors.RESET}")
            print(f"{Colors.RED}{Colors.BOLD}║{'GAME OVER!'.center(30)}║{Colors.RESET}")
            if self.score > self.high_score:
                print(f"{Colors.GREEN}{Colors.BOLD}║{'NEW HIGH SCORE!'.center(30)}║{Colors.RESET}")
            print(f"{Colors.RED}{Colors.BOLD}║{'Press any key to exit...'.center(30)}║{Colors.RESET}")
            print(f"{Colors.RED}{Colors.BOLD}╚{'═' * 30}╝{Colors.RESET}")
    
    def get_input(self):
        """Get keyboard input without blocking"""
        if msvcrt.kbhit():
            key = msvcrt.getch()
            
            # Handle special keys (arrow keys)
            if key == b'\\xe0':  # Special key prefix on Windows
                key = msvcrt.getch()  # Get the actual key
                if key == b'H':  # Up arrow
                    if self.direction != (0, 1):  # Can't reverse into itself
                        self.direction = (0, -1)
                elif key == b'P':  # Down arrow
                    if self.direction != (0, -1):
                        self.direction = (0, 1)
                elif key == b'K':  # Left arrow
                    if self.direction != (1, 0):
                        self.direction = (-1, 0)
                elif key == b'M':  # Right arrow
                    if self.direction != (-1, 0):
                        self.direction = (1, 0)
            else:
                # Handle regular keys
                try:
                    key = key.decode('utf-8').lower()
                    if key == 'w':
                        if self.direction != (0, 1):  # Can't reverse into itself
                            self.direction = (0, -1)
                    elif key == 's':
                        if self.direction != (0, -1):
                            self.direction = (0, 1)
                    elif key == 'a':
                        if self.direction != (1, 0):
                            self.direction = (-1, 0)
                    elif key == 'd':
                        if self.direction != (-1, 0):
                            self.direction = (1, 0)
                    elif key == 'q':
                        self.save_high_score()
                        sys.exit()
                except UnicodeDecodeError:
                    pass  # Ignore keys that can't be decoded
    
    def move(self):
        """Move the snake"""
        if self.game_over:
            return
            
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # Check collision with walls
        if (new_head[0] <= 0 or new_head[0] >= self.width-1 or 
            new_head[1] <= 0 or new_head[1] >= self.height-1):
            self.game_over = True
            self.save_high_score()
            return
        
        # Check collision with itself
        if new_head in self.snake:
            self.game_over = True
            self.save_high_score()
            return
        
        # Add new head
        self.snake.insert(0, new_head)
        
        # Check if food was eaten
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
            # Play a simple "beep" sound effect (Windows)
            try:
                import winsound
                winsound.Beep(1000, 100)  # 1000Hz for 100ms
            except:
                pass
        else:
            # Remove tail if no food eaten
            self.snake.pop()
    
    def show_start_screen(self):
        """Display an attractive start screen"""
        os.system('cls')
        print(f"{Colors.CYAN}{Colors.BOLD}")
        print("╔════════════════════════════════════════════════════╗")
        print("║                                                    ║")
        print("║                🐍 SNAKE GAME 🐍                   ║")
        print("║                                                    ║")
        print("║              Enhanced Terminal Edition             ║")
        print("║                                                    ║")
        print("╠════════════════════════════════════════════════════╣")
        print(f"║  {Colors.WHITE}High Score: {Colors.YELLOW}{str(self.high_score).center(10)}{Colors.CYAN}                        ║")
        print("║                                                    ║")
        print(f"║  {Colors.WHITE}How to Play:{Colors.CYAN}                                 ║")
        print(f"║  {Colors.WHITE}• Use WASD or Arrow Keys to move{Colors.CYAN}            ║")
        print(f"║  {Colors.WHITE}• Eat food to grow and increase score{Colors.CYAN}       ║")
        print(f"║  {Colors.WHITE}• Avoid walls and your own body{Colors.CYAN}             ║")
        print(f"║  {Colors.WHITE}• Press Q to quit anytime{Colors.CYAN}                   ║")
        print("║                                                    ║")
        print("╠════════════════════════════════════════════════════╣")
        print(f"║          {Colors.GREEN}Press any key to start!{Colors.CYAN}              ║")
        print("║                                                    ║")
        print("╚════════════════════════════════════════════════════╝")
        print(f"{Colors.RESET}")
    
    def run(self):
        """Main game loop"""
        self.show_start_screen()
        msvcrt.getch()
        
        while True:
            self.get_input()
            self.move()
            self.draw()
            
            if self.game_over:
                msvcrt.getch()  # Wait for key press before exit
                break
                
            time.sleep(0.12)  # Slightly faster gameplay

if __name__ == "__main__":
    game = SnakeGame()
    game.run()
