# 🐍 Snake Game Collection

Two amazing versions of the classic Snake game for Windows!

## 🎮 Game Versions

### 1. Enhanced Terminal Version (`snake_game.py`)
A beautiful terminal-based Snake game with colors and enhanced visuals!

**Features:**
- 🌈 **Colorful graphics** with ANSI color codes
- 🎯 **High score tracking** (saved to file)
- 🎵 **Sound effects** when eating food
- 🖼️ **Beautiful borders** and fancy UI elements
- 🍎 **Animated food** with fruit emojis
- 📊 **Real-time stats** (score, high score, snake length)
- 🎪 **Attractive start screen** with instructions

**How to run:**
```bash
python snake_game.py
```

### 2. Modern GUI Version (`snake_game_gui.py`)
A professional GUI Snake game using tkinter with modern graphics!

**Features:**
- 🖱️ **Full GUI interface** with buttons and menus
- 🎨 **Modern design** with professional color scheme
- ⏸️ **Pause/Resume functionality**
- 🔄 **Restart button** for quick game reset
- 👁️ **Snake with eyes** and detailed graphics
- 💫 **Pulsing food animation**
- 📈 **Progressive speed increase**
- 🏆 **High score system** with separate tracking
- 📱 **Centered, resizable-locked window**

**How to run:**
```bash
python snake_game_gui.py
```

## 🎮 Controls

**Both versions support:**
- **W** or **Up Arrow**: Move up
- **A** or **Left Arrow**: Move left
- **S** or **Down Arrow**: Move down
- **D** or **Right Arrow**: Move right
- **Q**: Quit game (terminal version)

**GUI version additional controls:**
- **Spacebar**: Pause/Resume
- **Enter**: Restart after game over
- **Mouse**: Click buttons for game control

## 🏆 Game Rules

- Snake starts in the center of the playing field
- Eat food to grow longer and increase your score
- Each food item gives you 10 points
- Game ends if you hit walls or your own body
- Cannot reverse directly into your body (safety feature)
- GUI version speeds up as you score higher!

## 🎯 UI Improvements Made

### Terminal Version Enhancements:
1. **Colors**: Full ANSI color support with beautiful color scheme
2. **Unicode borders**: Fancy box-drawing characters (╔═╗║╚╝)
3. **Visual elements**: 
   - Green snake head (●) and yellow body (○)
   - Random fruit emojis for food (🍎🍊🍌🍇)
   - Colored statistics display
4. **Start screen**: Professional welcome screen with instructions
5. **Game over screen**: Highlighted game over message
6. **Sound effects**: Windows beep when eating food
7. **High score persistence**: Saves/loads high scores automatically

### GUI Version Features:
1. **Professional interface**: Modern flat design with custom colors
2. **Interactive elements**: Start, Pause, Restart buttons
3. **Visual feedback**: Snake with eyes, animated food
4. **Grid overlay**: Subtle grid for better visual alignment
5. **Responsive design**: Properly centered window
6. **Game state management**: Proper pause/resume functionality
7. **Progressive difficulty**: Speed increases with score

## 📁 Files Created

- `snake_game.py` - Enhanced terminal version with colors and animations
- `snake_game_gui.py` - Modern GUI version with tkinter
- `snake_high_score.txt` - High score storage for terminal version
- `snake_gui_high_score.txt` - High score storage for GUI version
- `README.md` - This documentation file

## 🚀 Quick Start

**For colorful terminal experience:**
```bash
python snake_game.py
```

**For modern GUI experience:**
```bash
python snake_game_gui.py
```

Both games are ready to run without any additional setup!

## 🎨 Why the UI is Better

The original simple version has been dramatically improved:

**Before:** Basic ASCII characters, no colors, simple functionality  
**After:** 
- Rich colors and animations
- Professional UI design
- Sound effects and visual feedback
- High score tracking
- Better user experience
- Multiple interface options

## 📸 Screenshots Description

### Terminal Version:
- Colorful game board with Unicode borders
- Real-time statistics display
- Professional start screen
- Animated fruit food items
- Color-coded snake (green head, yellow body)

### GUI Version:
- Modern window with dark theme
- Professional buttons and controls
- Snake with detailed eyes
- Pulsing food animation
- Grid overlay for better gameplay
- Centered game window

Enjoy playing both versions! 🎮🐍
