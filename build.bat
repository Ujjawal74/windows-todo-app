@echo off
echo === Cleaning old builds ===
rmdir /s /q build
rmdir /s /q dist
rmdir /s /q obf
if exist TodoApp.spec del TodoApp.spec

echo.
echo === Obfuscating todo_app.py with PyArmor ===
pyarmor gen --output obf todo_app.py

echo.
echo === Building executable with PyInstaller ===
pyinstaller --onefile --windowed --icon=app.ico --name TodoApp ^
--hidden-import=os ^
--hidden-import=sys ^
--hidden-import=sqlite3 ^
--hidden-import=PySide6 ^
--hidden-import=PySide6.QtWidgets ^
--hidden-import=PySide6.QtCore ^
--hidden-import=PySide6.QtGui ^
--add-data "obf/pyarmor_runtime_000000;pyarmor_runtime_000000" ^
obf\todo_app.py

echo.
echo === Build finished! ===
echo Your final exe is located in dist\TodoApp.exe
pause
