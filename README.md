# TodoApp

A simple, modern To-Do desktop application built with Python and PySide6, packaged as a Windows executable with PyInstaller and obfuscated using PyArmor.

## Features

- **Task Management**: Add, edit, and delete tasks with ease
- **Persistent Storage**: Data saved locally using SQLite database
- **Modern Interface**: Clean GUI built with PySide6
- **Source Protection**: Obfuscated Python code using PyArmor
- **Easy Installation**: Windows installer with desktop shortcut and uninstall support
- **Terms & Conditions**: Built-in license acceptance during installation

## Installation

1. Download `TodoApp_Installer.exe` from the releases page
2. Run the installer as administrator (if prompted)
3. Accept the Terms & Conditions
4. Choose your preferred installation folder
5. Complete the installation process
6. Launch the app from the desktop shortcut or Start Menu

## Development

### Prerequisites

- Python 3.10 or higher
- Required Python packages:
  - PySide6
  - PyInstaller
  - PyArmor

### Running in Development Mode

```bash
# Clone the repository
git clone <repository-url>
cd todoapp

# Install dependencies
pip install PySide6 PyInstaller pyarmor

# Run the application
python todo_app.py
```

### Building the Application

#### Step 1: Obfuscate the Source Code

```bash
pyarmor gen --output obf todo_app.py
```

#### Step 2: Build the Executable

```bash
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
```

#### Step 3: Create the Installer

1. Install [Inno Setup](https://jrsoftware.org/isinfo.php)
2. Open the provided `.iss` script file
3. Compile the installer using Inno Setup Compiler

The installer will be generated in the `Output` folder.

### Project Structure

```
TodoApp/
├── todo_app.py          # Main application file
├── app.ico              # Application icon
├── setup.iss            # Inno Setup installer script
├── license.txt          # Terms & Conditions file
├── README.md            # This file
└── dist/                # Built executable (generated)
    └── TodoApp.exe
```

## License

This project includes a `license.txt` file containing the Terms & Conditions that users must accept during installation. Please review and modify this file according to your licensing requirements.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

If you encounter any issues or have questions, please create an issue in the repository or contact the development team.

---

**Note**: This application requires Windows 10 or later for optimal performance.