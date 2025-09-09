import sys
import os
import sqlite3
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)
from PySide6.QtGui import QFont


# Database path in user AppData (persistent storage per user)
APPDATA = os.getenv("LOCALAPPDATA")
DB_DIR = os.path.join(APPDATA, "TodoApp")
DB_PATH = os.path.join(DB_DIR, "tasks.db")

os.makedirs(DB_DIR, exist_ok=True)


class TodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TodoApp")
        self.setGeometry(200, 200, 420, 520)

        # Layout
        layout = QVBoxLayout()

        # Input box
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Enter a new task...")
        layout.addWidget(self.input_box)

        # Buttons
        btn_layout = QHBoxLayout()
        add_btn = QPushButton("Add Task")
        add_btn.clicked.connect(self.add_task)
        delete_btn = QPushButton("Delete Task")
        delete_btn.clicked.connect(self.delete_task)

        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(delete_btn)
        layout.addLayout(btn_layout)

        # Task list
        self.task_list = QListWidget()
        layout.addWidget(self.task_list)

        self.setLayout(layout)

        # Init database
        self.conn = sqlite3.connect(DB_PATH)
        self.create_table()
        self.load_tasks()

        # Apply dark theme
        self.apply_dark_theme()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, task TEXT)"
        )
        self.conn.commit()

    def load_tasks(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT task FROM tasks")
        for row in cursor.fetchall():
            self.task_list.addItem(row[0])

    def add_task(self):
        task = self.input_box.text().strip()
        if task:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
            self.conn.commit()
            self.task_list.addItem(task)
            self.input_box.clear()
        else:
            QMessageBox.warning(self, "Error", "Task cannot be empty!")

    def delete_task(self):
        selected_item = self.task_list.currentItem()
        if selected_item:
            task_text = selected_item.text()
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE task = ?", (task_text,))
            self.conn.commit()
            self.task_list.takeItem(self.task_list.row(selected_item))
        else:
            QMessageBox.warning(self, "Error", "No task selected!")

    def apply_dark_theme(self):
        dark_style = """
            QWidget {
                background-color: #2e2e2e;
                color: #f0f0f0;
                font-size: 14px;
                font-family: Segoe UI, Arial;
            }
            QLineEdit {
                background-color: #3c3c3c;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 6px;
            }
            QPushButton {
                background-color: #444;
                border: none;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background-color: #555;
            }
            QListWidget {
                background-color: #3c3c3c;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 4px;
            }
        """
        self.setStyleSheet(dark_style)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TodoApp()
    window.show()
    sys.exit(app.exec())
