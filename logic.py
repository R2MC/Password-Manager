from PyQt6.QtWidgets import *
from gui import *
from account import *
from manager_logic import *




class Logic(QMainWindow, Ui_LoginWindow):
    def __init__(self) -> None:
        """Set up the login window and connect the buttons."""
        super().__init__()
        self.setupUi(self)

        self.loginButton.clicked.connect(lambda: self.login())
        self.createAccountButton.clicked.connect(lambda: self.create_account_clicked())

    def show_message(self, text: str, color: str) -> None:
        """Show a message in the message label in the given color."""
        self.messageLabel.setStyleSheet("color: " + color + ";")
        self.messageLabel.setText(text)

    def login(self) -> None:
        """Check the username and password against the accounts file."""
        username = self.usernameOrEmailLineEdit.text().strip().lower()
        password = self.passwordLineEdit.text()

        if username == "" or password == "":
            self.show_message("Please enter a username and password.", "red")
        elif check_login(username, password):
            self.manager = ManagerLogic(username)
            self.manager.show()
            self.close()
        else:
            self.show_message("Incorrect username or password.", "red")

    def create_account_clicked(self) -> None:
        """Make a new account from the username and password boxes."""
        username = self.usernameOrEmailLineEdit.text().strip().lower()
        password = self.passwordLineEdit.text()

        if username == "" or password == "":
            self.show_message("Please enter a username and password.", "red")
        elif len(password) < 8:
            self.show_message("Password must be at least 8 characters.", "red")
        else:
            try:
                if create_account(username, password):
                    self.show_message("Account created. You can log in now.", "green")
                    self.passwordLineEdit.clear()
                else:
                    self.show_message("That username is already taken.", "red")
            except OSError:
                self.show_message("Could not save the account. Is the file open?", "red")
