from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Signal
from session_manager import SessionManager
from database_singleton import DatabaseSingleton

class HomePage(QWidget):
    navigate = Signal(int)

    def __init__(self):
        super().__init__()
        
        # DEMO: Accessing the Singleton Service
        self.db = DatabaseSingleton()
        
        # DEMO: Setting Session Data
        SessionManager.set("current_user", "AdminUser")
        SessionManager.set("login_time", "10:00 AM")

        layout = QVBoxLayout()
        
        self.label_welcome = QLabel("Welcome to the Home Page")
        self.label_welcome.setStyleSheet("font-size: 18px; font-weight: bold;")
        
        # Show that we are connected to the singleton
        self.label_status = QLabel(f"DB Status: {self.db.connection_id}")
        
        self.btn_go_page2 = QPushButton("Go to Page 2")
        self.btn_go_page2.clicked.connect(lambda: self.navigate.emit(1))
        
        layout.addWidget(self.label_welcome)
        layout.addWidget(self.label_status)
        layout.addWidget(self.btn_go_page2)
        
        self.setLayout(layout)