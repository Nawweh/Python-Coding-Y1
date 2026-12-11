from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QMainWindow, QGridLayout, QLabel, QLineEdit, QStackedWidget, QToolBar, QComboBox
)

from PyQt6.QtGui import (
    QAction, QPixmap
)

from PyQt6.QtCore import (
    Qt, 
)

from pathlib import Path
import sqlite3
import bcrypt
import sys

special_char = ["!","@","=","&","?",">","<"]
alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
numbers = ["1","2","3","4","5","6","7","8","9","0"]
days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

FILE_PATH = Path(__file__).parent
DB_PATH = (FILE_PATH/"Task 2 db.db")

#sets the toolbar up and makes a deafult layout that is continued to every page
class Task_2_App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.stack = QStackedWidget(self)

        p1 = home()
        p2 = register()
        p3 = login()
        p4 = workout_planner()



        self.stack.addWidget(p1)
        self.stack.addWidget(p2)
        self.stack.addWidget(p3)
        self.stack.addWidget(p4)

#makes the tolbar and sets it so that it cant be moved or hidden
        toolbar = QToolBar("main toolbar")
        toolbar.toggleViewAction().setVisible(False)
        toolbar.setMovable(False)

        self.addToolBar(toolbar)


#makes a button on the toolbar that links to a specific page
        p1_action = QAction("home",self)
        p1_action.setStatusTip("Home")
        p1_action.triggered.connect(lambda:self.display(0))
        toolbar.addAction(p1_action)

        p2_action = QAction("register",self)
        p2_action.setStatusTip("Register Account")
        p2_action.triggered.connect(lambda:self.display(1))
        toolbar.addAction(p2_action)

        p3_action = QAction("login",self)
        p3_action.setStatusTip("Login")
        p3_action.triggered.connect(lambda:self.display(2))
        toolbar.addAction(p3_action)

        p4_action = QAction("Plan Workout",self)
        p4_action.setStatusTip("Plan your workout")
        p4_action.triggered.connect(lambda:self.display(3))
        toolbar.addAction(p4_action)

        self.setCentralWidget(self.stack)

#sets the window title and makes the size scale to the minimum required to display the information on the page
        self.setGeometry(100,100 ,400,400)
        self.setWindowTitle("Task 2 HIIIIIIIIIIII")
        self.setFixedSize(0,0)
        self.show()

#changes the index based on what toolbar action was selected
    def display(self,i):
        self.stack.setCurrentIndex(i)


#simple login system
class login(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(100,100 , 300,200)

        self.grid = QGridLayout()
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.title_label = QLabel("Login")
        self.title_label.setObjectName("l_title")
        self.grid.addWidget(self.title_label, 0,0, alignment = Qt.AlignmentFlag.AlignCenter)

        self.user_label = QLabel("Username")
        self.grid.addWidget(self.user_label, 2,0)

        self.name_input = QLineEdit(placeholderText = "Provide Username")
        self.name_input.setFixedWidth(315)
        self.grid.addWidget(self.name_input)

        self.empty_label = QLabel()
        self.grid.addWidget(self.empty_label, 4,0)

        self.pass_label = QLabel("Password")
        self.grid.addWidget(self.pass_label, 6,0)

        self.pass_input = QLineEdit(placeholderText = "Provide Password")
        self.pass_input.setFixedWidth(315)
        self.grid.addWidget(self.pass_input)

        self.submit_button = QPushButton("Input Credentials")
        self.submit_button.clicked.connect(self.user_check)
        self.submit_button.setFixedWidth(150)
        self.grid.addWidget(self.submit_button, 8,0, alignment = Qt.AlignmentFlag.AlignCenter)

        self.submit_label = QLabel()
        self.grid.addWidget(self.submit_label, 10,0)

        self.setLayout(self.grid)

#checks if the username is within the database then checks the hashed password
    def user_check(self):
        username = self.name_input.text()
        password = self.pass_input.text()
        try:

            with get_db_connection() as conn:
                user_pass = conn.execute('''SELECT password FROM Users
                WHERE username = (?)''',(username,)).fetchone()

#tries to select the password, if it errors that means the username is incorrect and will state as such
            user_password = user_pass[0]
            password = password.encode("utf-8")
            hash_check = bcrypt.checkpw(password, user_password)

            if hash_check == True:
                self.submit_label.setText("Login Successful")

            else:
                self.submit_label.setText("Username or password is incorrect")

        except:
            self.submit_label.setText("Username or password is incorrect")


#allows users to create an account
class register(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setGeometry(100,100 , 300,200)

        self.grid = QGridLayout()
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.title_label = QLabel("Register Account")
        self.title_label.setObjectName("r_title")
        self.grid.addWidget(self.title_label, 0,0, alignment = Qt.AlignmentFlag.AlignCenter)

        
        self.name_label = QLabel("Name")
        self.grid.addWidget(self.name_label, 2,0)

        self.name_input = QLineEdit(placeholderText = "Provide Name")
        self.name_input.setFixedWidth(325)
        self.grid.addWidget(self.name_input)

        self.empty_label = QLabel()
        self.grid.addWidget(self.empty_label, 4,0)

        self.user_label = QLabel("Username")
        self.grid.addWidget(self.user_label, 6,0)

        self.username_input = QLineEdit(placeholderText = "Provide Username")
        self.username_input.setFixedWidth(325)
        self.grid.addWidget(self.username_input)

        self.empty_label = QLabel()
        self.grid.addWidget(self.empty_label, 8,0)

        self.pass_label = QLabel("Password")
        self.grid.addWidget(self.pass_label, 10,0)

        self.pass_input = QLineEdit(placeholderText = "Provide Password")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pass_input.setFixedWidth(325)
        self.grid.addWidget(self.pass_input)
        
        self.pass_label = QLabel('''password must:
        - be between 8 and 20 characters
        - contain a special character (eg: @)
        - contain both an uppercase and lowercase letter
        - contain a number''')
        self.grid.addWidget(self.pass_label, 12,0)

        self.submit_button = QPushButton("Input Credentials")
        self.submit_button.clicked.connect(self.verify_data)
        self.submit_button.setFixedWidth(150)
        self.grid.addWidget(self.submit_button, 14,0, alignment = Qt.AlignmentFlag.AlignCenter)

        self.submit_label = QLabel()
        self.grid.addWidget(self.submit_label, 16,0)

        self.setLayout(self.grid)

#verifies that the data inputted is valid for the database
    def verify_data(self):
        invalid = False

        is_sp = False
        char_lower = False
        char_upper = False
        is_num = False

        name = self.name_input.text()
        username = self.username_input.text()
        user_pass = self.pass_input.text()

        with get_db_connection() as conn:
            Users = conn.execute('''SELECT * FROM Users''')

        for i in Users:
             if i["username"] == username:
                self.submit_label.setText("Username is already in use")
                invalid = True

#each character is checked in the password against 4 different rules to see if its valid or not
        for character in user_pass:
            for sp_char in special_char:
                if sp_char == character:
                    is_sp = True

            for letter in alphabet:
                if character == letter:
                    char_lower = True

                elif character == letter.upper():
                    char_upper = True

            for number in numbers:
                if character == number:
                    is_num = True

#checks inputs against 6 criteria to make sure that it is valid

        if name == "" or username == "" or user_pass == "":
            invalid = True
            self.submit_label.setText("Fields cannot be empty")

        elif is_sp == False:
            invalid = True
            self.submit_label.setText("Password must contain a special character")

        elif char_lower == False:
            invalid = True
            self.submit_label.setText("Password must contain a lowercase letter")

        elif char_upper == False:
            invalid = True
            self.submit_label.setText("Password must contain an uppercase letter")

        elif is_num == False:
            invalid = True
            self.submit_label.setText("Password must contain number")

        elif len(name) > 20 or len(username) > 20 or len(user_pass) > 20:
            self.submit_label.setText('''Fields cannot be greater than 20 characters''')
            invalid = True

        elif len(user_pass) < 8:
            self.submit_label.setText('''password must be greater than 8 characters''')
            invalid = True
        

        if invalid == False:
            self.submit_label.setText("Account has been made")

#hashes the password
            password=user_pass.encode("utf-8")
            salt=bcrypt.gensalt()
            hash_pass = bcrypt.hashpw(password, salt)

            with get_db_connection() as conn:
                conn.execute('''INSERT INTO Users (name, username, password)
                VALUES (?,?,?)''',(name, username, hash_pass))
        

#home/about us page to give info on the business. also the first page you see
class home(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(100,100 , 300,200)

        self.grid = QGridLayout()
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)

        IMG_PATH = str(FILE_PATH/"tf_workout_image.png")

        self.workout = QLabel(self)
        pixmap = QPixmap(IMG_PATH)
        pixmap = pixmap.scaled(360, 240, Qt.AspectRatioMode.KeepAspectRatio)
        self.workout.setPixmap(pixmap)

        self.grid.addWidget(self.workout, 0,0)

        self.title_label = QLabel("Home Page")
        self.title_label.setObjectName("r_title")
        self.grid.addWidget(self.title_label, 2,0, alignment = Qt.AlignmentFlag.AlignCenter)

<<<<<<< HEAD
        self.main_label = QLabel("just pretend there is info here")
=======
        self.main_label = QLabel("Just pretend there's info here")
>>>>>>> 333a0a4e343a48be1ce29c44918ec60704d620b5
        self.main_label.setObjectName("main_text")
        self.grid.addWidget(self.main_label, 4,0, alignment = Qt.AlignmentFlag.AlignCenter)

        self.setLayout(self.grid)


class workout_planner(QWidget):
    def __init__(self):
        super().__init__()

        self.setGeometry(100,100 , 300,200)
        count = 0

        self.grid = QGridLayout()
        self.grid.setAlignment(Qt.AlignmentFlag.AlignTop)
        for i in range (7):

            day = days[i]

            day_label = QLabel(day)
            self.grid.addWidget(day_label, count,0)
            count+=1

            combo_label = QComboBox()
            combo_label.addItems(["Rest Day","Cardio","Push Day","Pull Day","Leg Day"])
            self.grid.addWidget(combo_label, count,0)
            count+=1

            empty_space = QLabel()
            self.grid.addWidget(empty_space, count,0)
            count+=1


        self.setLayout(self.grid)
def get_db_connection():
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

def create_tables():
    with get_db_connection() as conn:
                conn.execute('''CREATE TABLE IF NOT EXISTS Users(
                user_id INTEGER PRIMARY KEY,
                name CHAR(20),
                username CHAR(20),
                password CHAR(20)
                );''')

create_tables()

app = QApplication(sys.argv)
app.setStyleSheet(open(FILE_PATH/"Design.css","r").read())
ex = Task_2_App()
sys.exit(app.exec())


