#!/usr/bin/env python3
"""
Build script to create Snake Game executable
"""
import subprocess
import sys
import os
import shutil

def create_executable():
    """Create the Snake Game executable"""
    print("🔨 Building Snake Game Executable...")
    
    # Check if required files exist
    required_files = [
        'snake_game_launcher.py',
        'snake_game.py', 
        'snake_game_gui.py',
        'snake_icon.ico'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',                     # Create single executable file
        '--windowed',                    # No console window (GUI app)
        '--icon=snake_icon.ico',         # Use our custom icon
        '--name=SnakeGameCollection',    # Name of executable
        '--add-data=snake_game.py;.',    # Include game modules
        '--add-data=snake_game_gui.py;.',
        '--clean',                       # Clean build directory
        '--noconfirm',                   # Overwrite without asking
        'snake_game_launcher.py'         # Main script
    ]
    
    print(f"📦 Running: {' '.join(cmd)}")
    
    try:
        # Run PyInstaller
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Build successful!")
            
            # Check if executable was created
            exe_path = os.path.join('dist', 'SnakeGameCollection.exe')
            if os.path.exists(exe_path):
                file_size = os.path.getsize(exe_path) / (1024 * 1024)
                print(f"✅ Executable created: {exe_path}")
                print(f"📊 File size: {file_size:.1f} MB")
                
                # Create a desktop shortcut script
                create_desktop_shortcut_script(exe_path)
                
                print()
                print("🎮 Your Snake Game is ready!")
                print(f"📁 Location: {os.path.abspath(exe_path)}")
                print("🖱️ Double-click the .exe file to play!")
                print("🖥️ Or run create_shortcut.bat to create a desktop shortcut")
                return True
            else:
                print("❌ Executable not found in dist folder")
                return False
        else:
            print("❌ Build failed!")
            print("Error output:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error during build: {e}")
        return False

def create_desktop_shortcut_script(exe_path):
    """Create a batch file to create desktop shortcut"""
    shortcut_script = """@echo off
echo Creating desktop shortcut for Snake Game...

set "exe_path=%~dp0SnakeGameCollection.exe"
set "desktop=%USERPROFILE%\\Desktop"
set "shortcut=%desktop%\\Snake Game Collection.lnk"

powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%shortcut%'); $Shortcut.TargetPath = '%exe_path%'; $Shortcut.WorkingDirectory = '%~dp0'; $Shortcut.IconLocation = '%exe_path%'; $Shortcut.Description = 'Snake Game Collection - Enhanced Terminal and GUI Games'; $Shortcut.Save()"

echo Desktop shortcut created successfully!
echo You can now find "Snake Game Collection" on your desktop.
pause
"""
    
    with open('create_shortcut.bat', 'w') as f:
        f.write(shortcut_script)
    
    print("✅ Created create_shortcut.bat for desktop shortcut")

def clean_build_files():
    """Clean up build artifacts"""
    dirs_to_remove = ['build', '__pycache__']
    files_to_remove = ['SnakeGameCollection.spec']
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"🧹 Cleaned up {dir_name}/")
    
    for file_name in files_to_remove:
        if os.path.exists(file_name):
            os.remove(file_name)
            print(f"🧹 Cleaned up {file_name}")

if __name__ == "__main__":
    print("🐍 Snake Game Collection - Build Script")
    print("=" * 50)
    
    success = create_executable()
    
    if success:
        print()
        print("🎉 Build completed successfully!")
        print("🎮 Your one-click Snake Game is ready to play!")
        
        # Ask if user wants to clean up build files
        response = input("\\nDo you want to clean up build files? (y/n): ").lower()
        if response == 'y':
            clean_build_files()
    else:
        print("❌ Build failed. Please check the errors above.")
        sys.exit(1)
