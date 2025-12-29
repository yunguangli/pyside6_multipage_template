import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget
from homepage import HomePage
from page2 import Page2
from page3 import Page3

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Multi-Page App with Singleton & Session")
        self.resize(400, 300)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.home_page = HomePage()
        self.page_2 = Page2()
        self.page_3 = Page3()

        self.stack.addWidget(self.home_page) # Index 0
        self.stack.addWidget(self.page_2)    # Index 1
        self.stack.addWidget(self.page_3)    # Index 2

        self.home_page.navigate.connect(self.switch_page)
        self.page_2.navigate.connect(self.switch_page)
        self.page_3.navigate.connect(self.switch_page)

    def switch_page(self, index):
        self.stack.setCurrentIndex(index)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())