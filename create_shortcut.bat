@echo off
echo Creating desktop shortcut for Snake Game...

set "exe_path=%~dp0SnakeGameCollection.exe"
set "desktop=%USERPROFILE%\Desktop"
set "shortcut=%desktop%\Snake Game Collection.lnk"

powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%shortcut%'); $Shortcut.TargetPath = '%exe_path%'; $Shortcut.WorkingDirectory = '%~dp0'; $Shortcut.IconLocation = '%exe_path%'; $Shortcut.Description = 'Snake Game Collection - Enhanced Terminal and GUI Games'; $Shortcut.Save()"

echo Desktop shortcut created successfully!
echo You can now find "Snake Game Collection" on your desktop.
pause
