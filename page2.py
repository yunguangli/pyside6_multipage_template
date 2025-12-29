from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
from PySide6.QtCore import Signal
from database_singleton import DatabaseSingleton

class Page2(QWidget):
    navigate = Signal(int)

    def __init__(self):
        super().__init__()
        
        # Access Singleton
        self.db = DatabaseSingleton()

        layout = QVBoxLayout()
        
        self.label_title = QLabel("This is Page 2")
        self.label_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        
        self.btn_query = QPushButton("Test DB Query (Console)")
        # Simulate a DB operation using the singleton
        self.btn_query.clicked.connect(self.run_simulation)
        
        self.btn_back = QPushButton("Back to Home Page")
        self.btn_back.clicked.connect(lambda: self.navigate.emit(0))
        
        self.btn_forward = QPushButton("Go to Page 3")
        self.btn_forward.clicked.connect(lambda: self.navigate.emit(2))
        
        layout.addWidget(self.label_title)
        layout.addWidget(self.btn_query)
        layout.addWidget(self.btn_back)
        layout.addWidget(self.btn_forward)
        
        self.setLayout(layout)

    def run_simulation(self):
        result = self.db.execute_query("SELECT * FROM users")
        print(result)
        # Optional: Show in UI (usually better to use signals for threading, 
        # but this is a simple demo)
        print("Check your console for the query result.")