from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Signal
from session_manager import SessionManager

class Page3(QWidget):
    navigate = Signal(int)

    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        
        self.label_title = QLabel("This is Page 3")
        self.label_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        
        # DEMO: Retrieving Session Data
        user = SessionManager.get("current_user")
        time = SessionManager.get("login_time")
        
        self.label_user_info = QLabel(f"Logged in as: {user}\nSince: {time}")
        self.label_user_info.setStyleSheet("color: green; font-weight: bold;")

        self.btn_back = QPushButton("Back to Page 2")
        self.btn_back.clicked.connect(lambda: self.navigate.emit(1))
        
        self.btn_home = QPushButton("Go to Home Page")
        self.btn_home.clicked.connect(lambda: self.navigate.emit(0))
        
        layout.addWidget(self.label_title)
        layout.addWidget(self.label_user_info)
        layout.addWidget(self.btn_back)
        layout.addWidget(self.btn_home)
        
        self.setLayout(layout)