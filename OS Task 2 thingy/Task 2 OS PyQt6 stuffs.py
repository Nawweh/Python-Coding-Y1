from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QMainWindow, QGridLayout, QLabel, QLineEdit, QStackedWidget, QToolBar
)

from PyQt6.QtGui import (
    QAction,
)

from PyQt6.QtCore import (
    Qt,
)

from pathlib import Path
import sqlite3
import sys

FILE_PATH = Path(__file__).parent
DB_PATH = (FILE_PATH/"Task 2 db.db")

class Task_2_App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.stack = QStackedWidget(self)

        p1 = login()
        p2 = page_2()
        p3 = page_3()
        p4 = page_4()

        self.stack.addWidget(p1)
        self.stack.addWidget(p2)
        self.stack.addWidget(p3)
        self.stack.addWidget(p4)

        toolbar = QToolBar("main toolbar")

        self.addToolBar(toolbar)

        p1_action = QAction("&login",self)
        p1_action.setStatusTip("Change To Page 1")
        p1_action.triggered.connect(lambda:self.display(0))
        toolbar.addAction(p1_action)

        p2_action = QAction("page 2",self)
        p2_action.setStatusTip("Change To Page 2")
        p2_action.triggered.connect(lambda:self.display(1))
        toolbar.addAction(p2_action)

        p3_action = QAction("page 3",self)
        p3_action.setStatusTip("Change To Page 3")
        p3_action.triggered.connect(lambda:self.display(2))
        toolbar.addAction(p3_action)

        p4_action = QAction("page 4",self)
        p4_action.setStatusTip("Change To Page 4")
        p4_action.triggered.connect(lambda:self.display(3))
        toolbar.addAction(p4_action)

        self.setCentralWidget(self.stack)

        self.setGeometry(100,100 ,400,400)
        self.setWindowTitle("Task 2 HIIIIIIIIIIII")
        self.show()

    def display(self,i):
        self.stack.setCurrentIndex(i)


class login(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(100,100 , 300,200)

        self.grid = QGridLayout()
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.user_label = QLabel("Enter Your Username")
        self.grid.addWidget(self.user_label, 0,0)

        self.name_input = QLineEdit(placeholderText = "Provide Username")
        self.grid.addWidget(self.name_input)

        self.pass_label = QLabel("Enter Your Password")
        self.grid.addWidget(self.pass_label, 2,0)

        self.pass_input = QLineEdit(placeholderText = "Provide Password")
        self.grid.addWidget(self.pass_input)

        self.submit_button = QPushButton("Input Credentials")
        self.submit_button.clicked.connect(self.user_check)

        self.submit_label = QLabel()
        self.grid.addWidget(self.submit_label, 6,0)

        self.setLayout(self.grid)

    def user_check(self):
        name = self.name_input.text()
        password = self.pass_input.text()
        user_pass = name + password



class page_2(QWidget):
    def __init__(self):
        super().__init__()

class page_3(QWidget):
    def __init__(self):
        super().__init__()

class page_4(QWidget):
    def __init__(self):
        super().__init__()

app = QApplication(sys.argv)
ex = Task_2_App()
sys.exit(app.exec())

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    with get_db_connection() as conn:
        conn.execute(''' ''')